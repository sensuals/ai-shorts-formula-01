# AI Shorts Formula entry
# Writes the locked formula text to /output/entry.txt.
# Formula: hook lock (0-2s alarm frame with ledger balance $214->$205 and a
# gas loop timestamped at 24s), caption system (1-word Anton karaoke,
# #FFD400 on money/time/verb words as proof, red on fail, timed for muted
# viewing), retention beat map with balance arithmetic per beat, the fail
# itself as re-hook, named re-hooks at 8s and 20s, tool chain, applied beat
# by beat to the testnet-farm example Short. Three locks carry to the next
# Short; only the closing question changes.

ENTRY = (
    "0-2 06:00alarm$214\u2192$205'AI made $214\u2014broke.'Loop:gas@24 "
    "1w Anton84y64% #FFD400 $/time/verb=proof RED=fail .3s/w muted "
    "R2-8 02faucet+84,8-14 03:30swap+120,14-20 05stake+10,20-24gas-9 FAIL=RH,"
    "24-30 $205'Fix gas tmrw?'\u2192alarmRH@8/20 "
    "T:Kling9:16,11Labs1.05x,CapCut,cut1.5 S:3locks,newQ"
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
