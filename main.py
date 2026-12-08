# AI Shorts Formula entry
# Writes the locked formula text to /output/entry.txt.
# Formula: hook lock (0-2s black alarm frame, question line), caption system
# (1-word Montserrat, live word yellow, fail/gas red for stakes), retention
# beat map with re-hooks at 8s and 20s, tool chain, applied beat by beat
# to the testnet-farm example Short. Locks stay fixed across the series;
# the balance, the fail and the closing question change daily.

ENTRY = (
    "0-2black06:00 alarm,$12\u2192$31'AI farmed while I slept\u20141tx broke?' "
    "1w Mont800/64 low,YEL=live RED=fail/gas:stakes "
    "R2-8 02faucet,8-14 03:30swap,14-20 05stake,20-25 FAIL,"
    "25-30 $31+'Tmrw:beat gas?'\u2192alarm RH@8/20 "
    "T:Runway9:16/5s,11Labs1.1x,CapCut1080/30,cut<2s "
    "S:locks fixed,$/fail/Q new"
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
