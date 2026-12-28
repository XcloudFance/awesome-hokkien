import os,re,time,json,sys,torch
from huggingface_hub import snapshot_download
from opencc import OpenCC
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel
os.environ["HF_HUB_OFFLINE"]="1"
base=snapshot_download("unsloth/gemma-3-12b-it-bnb-4bit",allow_patterns=["*.json","*.safetensors","*.jinja","*.model"])
ad=snapshot_download("Speech-AI-Research-Center/SARC-Taigi-LLM-12b",allow_patterns=["adapter_*","*.json","*.jinja"])
tok=AutoTokenizer.from_pretrained(ad)
model=PeftModel.from_pretrained(AutoModelForCausalLM.from_pretrained(base,device_map="auto",dtype=torch.bfloat16),ad).eval()
cc=OpenCC("s2twp")
SYS=("你是專業的台語（臺灣閩南語）翻譯員。請將下面的內容翻譯成台語漢字（臺灣台語漢字），只輸出翻譯結果，不要解釋。"
     "英文、數字、符號、專有名詞（模型名、機構名、檔案名）照原樣保留，不要翻譯。"
     "用語：語音辨識、語音合成、資料集、權重、連結、許可證、論文、模型。")
SHOTS=[("只放連結，不複製別人的模型權重、音訊或資料。","干焦放連結，無複製別人的模型權重、音訊抑是資料。"),
       ("性能數字要註明來源和測試集，並標明是否為作者自測。","效能數字愛註明來源佮測試集，並標明是毋是作者自測。")]
FIX=[("鏈接","連結"),("數據集","資料集"),("語音識別","語音辨識"),("信息","資訊"),("軟件","軟體"),("視頻","影片"),("質量","品質"),("默認","預設")]
def gen(src,sample=False):
    msgs=[]
    for i,(a,b) in enumerate(SHOTS):
        msgs+= [{"role":"user","content":(SYS+"\n\n" if i==0 else "")+"請翻譯成台語漢字：\n"+a},{"role":"assistant","content":b}]
    msgs.append({"role":"user","content":"請翻譯成台語漢字：\n"+src})
    p=tok.apply_chat_template(msgs,tokenize=False,add_generation_prompt=True)
    inp=tok(p,return_tensors="pt",add_special_tokens=False).to(model.device)
    kw=dict(do_sample=True,temperature=0.4,top_p=0.9) if sample else dict(do_sample=False)
    with torch.no_grad(): out=model.generate(**inp,max_new_tokens=int(len(src)*3)+30,**kw)
    r=tok.decode(out[0][inp["input_ids"].shape[1]:],skip_special_tokens=True).strip()
    return r.split("\n")[0].strip()
MASKRE=re.compile(r"[A-Za-z0-9][A-Za-z0-9\-\.\+_/%:]*[A-Za-z0-9%]|[A-Za-z0-9]")
def mask(t):
    mp={}
    def f(m):
        if re.search(r"\d|[\-\.\+/]",m.group()):
            k="QX"+chr(65+len(mp)//26)+chr(65+len(mp)%26); mp[k]=m.group(); return k
        return m.group()
    return MASKRE.sub(f,t),mp
def unmask(t,mp):
    for k,v in mp.items(): t=t.replace(k,v)
    return t
def tidy(o,src):
    o=re.sub(r"\s*([，。：；、）])",r"\1",o); o=re.sub(r"([（])\s*",r"\1",o)
    if re.search(r"[\u4e00-\u9fff]",o): o=re.sub(r"\s*\(\s*","（",o); o=re.sub(r"\s*\)","）",o)
    o=re.sub(r"\s+[,:;]\s*",lambda m:{",":"，",":":"：",";":"；"}[m.group().strip()[0]],o)
    o=re.sub(r"(?<=[\u4e00-\u9fff]) +(?=[\u4e00-\u9fff])"," ",o).replace("） ","）").replace(" （","（")
    if o.endswith("。") and not src.rstrip().endswith("。"): o=o[:-1]
    return o.strip()
def ok(src,out):
    if not out or len(out)>len(src)*3+20: return False
    for k in re.findall(r"QX[A-Z]{2}",src):
        if out.count(k)!=1: return False
    for w in re.findall(r"[A-Za-z][A-Za-z]{2,}",src):
        if w.startswith("QX"): continue
        if w not in out: return False
    return True
cache={}; log=[]; stats={"ok":0,"retry":0,"fallback":0}
def tr(seg):
    if not re.search(r"[\u4e00-\u9fff]",seg): return seg
    lead=re.match(r"^\s*",seg).group(0); trail=re.search(r"\s*$",seg).group(0); core=seg.strip()
    if core in cache: return lead+cache[core]+trail
    src=cc.convert(core)
    for x,y in FIX: src=src.replace(x,y)
    msrc,mp=mask(src); res=None
    for attempt in range(3):
        o=gen(msrc,sample=attempt>0)
        for a,b in FIX: o=o.replace(a,b)
        o=tidy(o,msrc)
        if ok(msrc,o): res=unmask(o,mp); stats["ok" if attempt==0 else "retry"]+=1; break
    if res is None:
        res=src; stats["fallback"]+=1; log.append(("FALLBACK",core))
    cache[core]=res
    return lead+res+trail
TOK=re.compile(r"(\[[^\]]*\]\([^)]*\)|`[^`]*`)")
def tr_inline(t):
    t=t.replace("**","")
    parts=TOK.split(t); out=[]
    for p in parts:
        m=re.match(r"^\[([^\]]*)\]\(([^)]*)\)$",p)
        if m: out.append("["+tr(m.group(1))+"]("+m.group(2)+")")
        elif p.startswith("`"): out.append(p)
        else: out.append(tr(p))
    return "".join(out)
src=open(os.path.expanduser("~/hokkien-test/README.zh-CN.md"),encoding="utf8").read().split("\n")
res=[]; t0=time.time()
for n,line in enumerate(src):
    if line.startswith("|"):
        cells=line.split("|")
        res.append("|".join([cells[0]]+[tr_inline(c) if not re.fullmatch(r"[\s:\-]*",c) else c for c in cells[1:-1]]+[cells[-1]]))
    elif line.startswith("```") or not re.search(r"[\u4e00-\u9fff]",line): res.append(line)
    else:
        m=re.match(r"^(\s*(?:#+\s|>\s|[-*]\s|\d+\.\s)?)(.*)$",line)
        res.append(m.group(1)+tr_inline(m.group(2)))
    if n%10==0: print("LINE",n,"/",len(src),round(time.time()-t0),"s",stats,flush=True)
open(os.path.expanduser("~/hokkien-test/README.nan.md"),"w",encoding="utf8").write("\n".join(res))
json.dump(log,open(os.path.expanduser("~/hokkien-test/nan_fallbacks.json"),"w"),ensure_ascii=False,indent=1)
print("TRANSLATE_DONE",stats,"segments",len(cache),flush=True)
