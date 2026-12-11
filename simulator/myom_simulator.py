#!/usr/bin/env python3
"""MYOM hardware simulator: can your PC train your own AI model, and how long?
Usage: python3 myom_simulator.py --ram 16 --vram 0 --model 3 --tokens 5000000
"""
import argparse, math
MODELS={0.8:0.6,1.5:1.1,3:2.0,7:4.5,8:5.0,14:9.0,32:20.0}  # approx Q4 GB
def verdict(ram,vram,model,tokens):
    size=MODELS.get(model,model*0.62)
    qlora_vram={3:3.5,7:6,8:6.5,14:12,32:24}.get(model,model*0.85)
    method="RAG + LoRA" if vram>=qlora_vram else ("RAG only, train later" if ram>=8 else "RAG cloud-free small model")
    # rough throughput tokens/sec training
    tps = 900 if vram>=16 else 420 if vram>=8 else 140 if vram>0 else 2.7  # CPU training is slow, that is the honest point
    hours=tokens*3/tps/3600
    return size,qlora_vram,method,hours
if __name__=="__main__":
    p=argparse.ArgumentParser(description="MYOM: Make Your Own AI Model hardware simulator")
    p.add_argument("--ram",type=float,default=16); p.add_argument("--vram",type=float,default=0)
    p.add_argument("--model",type=float,default=3); p.add_argument("--tokens",type=int,default=5000000)
    a=p.parse_args(); size,qv,method,hours=verdict(a.ram,a.vram,a.model,a.tokens)
    print(f"Model {a.model}B  Q4 size ~{size:.1f} GB  QLoRA needs ~{qv:.1f} GB VRAM")
    print(f"Your PC: RAM {a.ram} GB, VRAM {a.vram} GB")
    print(f"Recommended path: {method}")
    print(f"Estimated fine-tune time for {a.tokens:,} tokens, 3 epochs: {hours:.1f} hours (pause and resume anytime)")
