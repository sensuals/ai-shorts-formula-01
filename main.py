# AI Shorts Formula entry
# Writes the locked formula text to /output/entry.txt.
# Formula: hook lock (0-2s black alarm frame, question line), caption system
# (1-word Montserrat, live word yellow, fail/gas red for stakes), retention
# beat map with re-hooks at 8s and 20s, tool chain with silence-cut and zoom
# settings, applied beat by beat to the testnet-farm example Short. Locks
# stay fixed across the series; the balance, the fail and the closing
# question change daily.

ENTRY = (
    "0-2black06:00alarm,$12\u2192$31'AI farmed as I slept\u20141tx broke?' "
    "1w Mont800/64low,YEL=live RED=fail/gas:stakes "
    "2-8 02faucet,8-14 03:30swap,14-20 05stake,20-25FAIL,"
    "25-30$31'Tmrw:beat gas?'\u2192alarm RH@8/20 "
    "T:Runway9:16/5,11Labs1.1x,CapCut1080/30,cut<2s,sil>.25,zoom1.08 "
    "S:locks,$/fail/Qnew"
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
