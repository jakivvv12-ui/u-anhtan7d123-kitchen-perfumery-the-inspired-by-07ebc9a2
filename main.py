import os

ENTRY = """Santal 33 inspired, 100g batch, 20% parfum (1 part concentrate : 4 parts alcohol).
Top: cardamom 1.2g, violet leaf absolute 0.6g.
Heart: iris butter 2.4g, papyrus 1.6g.
Base: sandalwood 8.0g, cedarwood 3.0g, ambrox 2.0g, leather accord 1.2g.
Concentrate 20.0g + perfumer's alcohol 80.0g = 100.0g.
Mix: melt iris butter and ambrox in a warm water bath, stir in sandalwood, cedarwood, leather, papyrus, then cardamom, violet leaf last; pour in alcohol slowly, swirling.
Macerate sealed in amber glass, cool and dark, 21 days, shaking every few days; coffee-filter, rest 7 days, bottle.
Patch test: one drop on inner elbow, wait 24h; skip if it itches or reddens; keep off broken skin, away from flame."""


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000 and text.strip(), "entry out of gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
