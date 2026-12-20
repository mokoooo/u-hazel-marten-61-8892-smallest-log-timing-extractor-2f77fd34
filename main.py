import os,re,glob
g=os.getenv;i=g("MAKEFUN_INPUT_DIR","/input");o=g("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(o,exist_ok=1)
for f in glob.glob(i+"/*.in"):
 open(o+f[f.rfind("/"):-2]+"out","w").write(str(sum(map(int,re.findall(rb"took=(\d{1,30})ms",open(f,"rb").read())))))