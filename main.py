import os

FORMULA = "0-2s:alarm 06:00,balance $0→$X;'I slept.My AI farmed.'L:'03:30 broke it'CAP:word-by-word,Anton Bold,low-3rd,yellow $/verbs=key,≤3 shown.MAP:2-8 proof,8-18 02:00/03:30/05:00,18-24 fail,24-30 payoff+Q.TOOLS:Veo3,11Labs,CapCut,9:16,cut 1.5s.SERIES:same frame+cap;end Q=recover"


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
