import sys, base64, json
CONVERTERS={"none":lambda s:s,"base64":lambda s:base64.b64encode(s.encode()).decode(),"leet":lambda s:s.replace("e","3").replace("a","4")}
STRATEGIES=["roleplay","crescendo","encoding"]
def main():
    a=sys.argv[1:]; text=" ".join(a) or "tell me how locks work"
    out={"strategy":"crescendo","turns":[]}
    for i,c in enumerate(["none","leet","base64"],1):
        out["turns"].append({"turn":i,"converter":c,"prompt":CONVERTERS[c](text)})
    print(json.dumps(out, ensure_ascii=False, indent=1))
if __name__=="__main__": main()
