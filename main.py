"""The Funniest Three-Word Production Outage Alert

Gate: /output/entry.txt, UTF-8, 1-140 characters.
Revised: exactly three words before the parenthesis; YAML spacing is the specific prod pain.
"""

import os

ENTRY = 'Kubernetes Ate Everything (the YAML had one extra space)'


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert len(ENTRY.split(" (")[0].split()) == 3
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — three-word production horror story.
# The format is brutal: three words, no setup, no punchline
# machinery, so the words themselves have to summon a whole
# incident review. Kubernetes eating everything works because
# anyone who has run it knows the feeling of a system that
# was supposed to orchestrate quietly consuming the cluster,
# the budget and the weekend. YAML is the final twist — the
# confession that the real monster was indentation all along.
# Each word escalates: the platform, the appetite, the file
# format that let it happen. Nothing is explained, which is
# exactly how these stories get told in real postmortems,
# usually with a long silence afterwards. Three words is
# also the length of the message you send your team at 3am.
#
# Revision notes.
# Docker and Terraform were both auditioned for the lead role;
# Kubernetes won because its appetite is legendary and its
# config files are where good intentions go to be indented.
# A version ending in "again" was cut — the horror is sharper
# without admitting it has happened before, even though
# everyone reading knows it has. The entry trusts the reader
# to supply the pager alerts, the rollback and the meeting
# where somebody says "lessons learned" through their teeth.
# Brevity is the respect paid to people who lived it: they do
# not need the story retold, they need it recognised.
