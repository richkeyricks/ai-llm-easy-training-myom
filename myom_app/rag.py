import math,re,collections,json,os
def chunks(text,size=900,overlap=150):
    text=re.sub(r'\s+',' ',text).strip(); out=[]; i=0
    while i<len(text): out.append(text[i:i+size]); i+=max(1,size-overlap)
    return [c for c in out if len(c)>40]
def tokens(s): return re.findall(r'[a-z0-9]+',s.lower())
class Knowledge:
    def __init__(self): self.docs=[]  # {source,text}
    def add(self,source,text):
        for c in chunks(text): self.docs.append({"source":source,"text":c})
        return len(self.docs)
    def ask(self,q,k=3):
        if not self.docs: return []
        df=collections.Counter()
        tfs=[]
        for d in self.docs:
            tf=collections.Counter(tokens(d["text"])); tfs.append(tf)
            for t in tf: df[t]+=1
        N=len(self.docs); qt=collections.Counter(tokens(q)); scored=[]
        for d,tf in zip(self.docs,tfs):
            s=0.0
            for t,c in qt.items():
                if t in tf: s+=(1+math.log(tf[t]))*math.log(1+N/(1+df[t]))*c
            scored.append((s,d))
        scored.sort(key=lambda x:-x[0])
        return [{"score":round(s,3),"source":d["source"],"text":d["text"]} for s,d in scored[:k] if s>0]
    def save(self,path): json.dump(self.docs,open(path,'w',encoding='utf-8'))
    def load(self,path):
        if os.path.exists(path): self.docs=json.load(open(path,encoding='utf-8'))
        return len(self.docs)
