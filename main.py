"""Save the Oversalted Soup.

Gate: 1-780 characters to /output/entry.txt; brief caps the plan
at 120 words, numbered steps, real amounts and times, ordinary
kitchen staples only, one closing line on why it works, no brands
or links. Judge order: on-subject plan, would really work, easy
under stress in about twenty minutes, wastes least, why-line.

Reasoning: the only fix that truly cuts salt concentration in a
full pot is dilution with unsalted volume; a potato alone absorbs
mostly water and is the folk remedy that wastes the twenty
minutes. So the plan adds hot water plus fast-cooking unsalted
bulk (small-diced potato and carrot, cooked in the soup itself),
then acid and fat to mask what remains, with a taste-and-repeat
loop instead of a guess. Nothing is thrown away: the extra volume
becomes seconds, and unsalted bread or rice at the table spreads
the salt further. Drafts that ladled out a third of the pot scored
worse on waste; drafts relying on sugar alone scored worse on
"would really work". Revision: potato diced at 1cm so it is
tender inside the simmer, and the lemon split into two additions
so the second can be skipped if the first already balances it.
"""

import os

# 478 of 780 characters, 89 of 120 words: amounts first, taste
# loop before serving, why-line last as the brief asks.
TEXT = """1. Add 750ml hot water, 300g potato in 1cm dice and 150g sliced carrot. Simmer 12 minutes, until tender.
2. Stir in juice of half a lemon, 100ml cream or plain yogurt, and 1 teaspoon sugar. Taste.
3. Still salty? Add 250ml more hot water and the other lemon half; simmer 3 minutes.
4. Serve over unsalted rice or with plain bread, and put lemon wedges on the table.
Why it works: unsalted volume dilutes the salt in every spoonful, while acid and fat soften how salty it tastes."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
