# AI Shorts Formula entry
# Writes the locked formula text to /output/entry.txt.
# Formula: hook lock (0-2s alarm frame with ledger balance $214->$205 and a
# gas loop timestamped at 24s), caption system (1-word Anton karaoke,
# #FFD400 on money/time/verb words as proof, red on fail, timed for muted
# viewing), retention beat map with balance arithmetic per beat, the fail
# itself as re-hook, named re-hooks at 8s and 20s, tool chain with exact
# rerunnable settings (Kling 2.1, 1080/30, ElevenLabs v3 at 1.05 speed,
# CapCut 1.5s cuts, -14 LUFS), applied beat by beat to the testnet-farm
# example Short. Locks carry to the next Short; only the question changes.

ENTRY = (
    "0-2:06:00alarm$214\u2192$205'AI made $214\u2014broke.'Loop:gas@24,"
    "1wAnton84@64#FFD400$/time/verb=proof,red=fail .3s/w,muted,"
    "2-8:02claim+84,8-14:03:30swap+120,14-20:05stake+10,20-24gas-9FAIL=RH,"
    "24-30$205'Fix gas tmrw?'\u2192alarmRH@8/20 "
    "T:Kling2.1,1080/30,ELv3/1.05,CapCut1.5,-14LUFS S:locks,newQ"
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
