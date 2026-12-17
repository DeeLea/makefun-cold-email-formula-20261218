"""Cold Email Formula Any Sales Team Can Send.

Deterministic Make.fun bounty entry: writes the formula to
/output/entry.txt (creating the directory if possible) and prints it.
"""

import os

ENTRY = """COLD EMAIL FORMULA (copy, fill {{placeholders}}, send)
RULE: 1 trigger, 1 pain, 1 proof, 1 CTA.

SUBJECTS - pick one:
1. {{first_name}}, quick idea for {{company}}
2. {{pain_point}} at {{company}}?
3. Saw {{trigger}} - worth a look?
4. 15 min to improve {{metric}}?

Hi {{first_name}},

Saw {{specific_trigger}} at {{company}} - congrats. Most {{role}} teams I talk to lose time/money on {{pain_point}} because {{root_cause}}.

We help {{similar_companies}} {{outcome}} with {{product}} - e.g. {{proof_result}}, without {{common_objection}}.

Open to a 15-min look at how it would work for {{company}} on {{day_1}} or {{day_2}}? If not, I will close the loop.

- {{your_name}}, {{your_title}}
P.S. {{personal_note_or_useful_resource}}

FOLLOW-UP (Day 3, same thread):
Subject: Re: {{original_subject}}
Hi {{first_name}} - floating this up. Want a 2-min teardown of {{pain_point}} for {{company}} instead of a call? Reply "send" and it is yours.
- {{your_name}}
"""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
