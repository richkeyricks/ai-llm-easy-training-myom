#!/usr/bin/env python3
"""Real LoRA training for MYOM. Needs: pip install torch transformers peft datasets accelerate
Example: python3 train_lora.py --base Qwen/Qwen2.5-1.5B-Instruct --data data/lora.jsonl --out my-model
Check the base model license first. Pause/resume via checkpoints in --out."""
import argparse
p=argparse.ArgumentParser(); p.add_argument('--base',default='Qwen/Qwen2.5-1.5B-Instruct')
p.add_argument('--data',default='data/lora.jsonl'); p.add_argument('--out',default='my-model')
p.add_argument('--epochs',type=float,default=1.0); a=p.parse_args()
try:
    import torch
    from datasets import load_dataset
    from transformers import AutoModelForCausalLM,AutoTokenizer,TrainingArguments,Trainer
    from peft import LoraConfig,get_peft_model
except ImportError as e:
    raise SystemExit(f"Install training deps first: pip install torch transformers peft datasets accelerate ({e})")
tok=AutoTokenizer.from_pretrained(a.base)
model=AutoModelForCausalLM.from_pretrained(a.base,torch_dtype='auto')
model=get_peft_model(model,LoraConfig(r=16,lora_alpha=32,target_modules=['q_proj','v_proj'],task_type='CAUSAL_LM'))
ds=load_dataset('json',data_files=a.data,split='train')
def fmt(x):
    t=f"### Instruction:\n{x['instruction']}\n### Input:\n{x['input']}\n### Response:\n{x['output']}"
    e=tok(t,truncation=True,max_length=1024); e['labels']=e['input_ids'][:]; return e
Trainer(model=model,args=TrainingArguments(output_dir=a.out,per_device_train_batch_size=1,
  gradient_accumulation_steps=8,num_train_epochs=a.epochs,save_steps=50,logging_steps=10),
  train_dataset=ds.map(fmt,remove_columns=ds.column_names)).train()
model.save_pretrained(a.out); tok.save_pretrained(a.out)
print(f"Saved your model adapter to {a.out}. Merge and export to GGUF for Ollama next.")
