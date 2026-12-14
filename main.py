# Battery Resigns: a phone battery at 3% files its grievances.
# Candidates weighed: the plain draft ("spent me on 47 tabs, the
# torch, and checking the weather from indoors"), a charger-betrayal
# version, a sofa/rain version, and an exit-interview framing.
# The exit interview wins: it gives the grievance list a scene,
# stacks four concrete offences in one breath, and lands the
# clean reversal -- not dying, resigning -- as the last word.
import os

# Revision: em dash for the pause before the reversal, and keep
# "resigning" as the final word so the punch lands last.
LINE = (
    "Exit interview at 3%: 47 tabs, torch left on, weather "
    "checked indoors, charger ignored. I'm not dying — I'm resigning."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("out", exist_ok=True)
        with open(os.path.join("out", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(len(LINE.split()), "words,", len(LINE), "chars")


if __name__ == "__main__":
    main()
