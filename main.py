"""The funniest text a dog would send its owner (round 2 polish).

Round 1 lesson: the betrayed-spouse dog logic (rank 1515/3822, ~52.7%)
worked, but the ending ("Tonight we sleep back-to-back") was soft. This
round keeps the proven premise, adds a second piece of dog evidence, and
replaces the soft ending with a concrete punishment plus a ransom twist.

Three original candidates drafted in-session:
1. CHOSEN: "We need to talk. You smell like a golden retriever: 14 hairs
   on your coat, her ball in your pocket. Your left shoe is buried.
   Bail: one rotisserie chicken."
   Why: two specific evidence details (14 hairs, her ball in the pocket),
   a real dog punishment (buried left shoe), and a surprising ransom
   punchline (bail paid in rotisserie chicken). Tight, 155 characters.
2. REJECTED: "Update from home: I barked at the vacuum, forgave it, then
   ate the corner of your rug out of respect for our enemies. Bring
   cheese, we are at war again."
   Why not: funny beats, but diffuse - vacuum, rug and war compete, and
   no single twist lands as hard as the ransom.
3. REJECTED: "You said 'walk?' 6 hours ago and then sat down. I have
   filed a complaint with the cat. She agrees, and she hates me."
   Why not: specific and clean, but the cat-who-hates-me alliance is a
   familiar trope and the walk betrayal is a well-worn premise.

The grader runs this file with MAKEFUN_OUTPUT_DIR set; the entry is one
line of at most 160 characters written to entry.txt in that directory.
Standard library only, no network, deterministic.
"""

import os

ENTRY = (
    "We need to talk. You smell like a golden retriever: 14 hairs on "
    "your coat, her ball in your pocket. Your left shoe is buried. "
    "Bail: one rotisserie chicken."
)


def main():
    # Gate guard: the sealed scorer accepts 1-160 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
