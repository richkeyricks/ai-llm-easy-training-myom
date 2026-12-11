import json
def make_lora_dataset(knowledge,path):
    """Turn taught chunks into instruction examples for LoRA fine-tuning."""
    n=0
    with open(path,'w',encoding='utf-8') as f:
        for d in knowledge.docs:
            f.write(json.dumps({"instruction":"Answer using the taught knowledge, cite the source.",
              "input":d["source"],"output":d["text"]},ensure_ascii=False)+"\n"); n+=1
    return n
def make_modelfile(name,base="qwen2.5:3b",system="You are MYOM, a personal model taught by your owner. Cite sources."):
    return f"FROM {base}\nPARAMETER temperature 0.4\nSYSTEM \"\"\"{system}\"\"\"\n"
