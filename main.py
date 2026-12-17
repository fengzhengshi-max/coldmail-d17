import os

ENTRY = """COLD EMAIL FORMULA — fill brackets, send as-is.

SUBJECT (pick one):
1. [Name], idea for [Company]'s [goal]
2. Saw [trigger] at [Company]
3. How [peer company] got [result]
4. [Pain point] at [Company]?

EMAIL:
Hi [First name],

Saw [trigger: launch, hire, post, expansion] at [Company]. Teams at that stage usually hit [pain point], because [cause in plain words].

We help [similar companies] get [measurable outcome] by [how it works]. [Proof: "Customer cut X by 32% in 6 weeks."]

Open to 15 minutes on [day]? I'll show exactly how it'd work for [Company] — and say so if it wouldn't.

[Your name], [title]
P.S. Wrong person? Reply "no" and I'll close the loop.

FOLLOW-UP (3 business days later, same thread):
Hi [First name], floating this up. If [pain point] is on your list this quarter, reply "yes" and I'll send two times for 15 minutes. A "no" helps too. — [Your name]

FILLED OPENER: "Saw Acme opened a Denver warehouse. Ops teams then hit stockouts, because counts lag sales."
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
