import os

LINE = "import{readFileSync}from'fs';\nconst rows=JSON.parse(readFileSync(0,'utf8'));\nconst seen=new Set(),out=[];\nfor(const r of rows)if(!seen.has(r.id)){seen.add(r.id);out.push(r)}\nout.sort((a,b)=>a.id-b.id);\nprocess.stdout.write(JSON.stringify(out));"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
