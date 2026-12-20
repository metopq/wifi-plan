import os
LINE='When the Wi-Fi dies, we light candles, open the board games, and finally learn who has been bluffing at Monopoly for years.'
out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(out,exist_ok=True)
open(os.path.join(out,"entry.txt"),"w").write(LINE+"\n")
print(LINE)
