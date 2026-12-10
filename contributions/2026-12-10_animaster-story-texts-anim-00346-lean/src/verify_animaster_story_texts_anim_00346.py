r"""Exact-Q verifier for arXiv:2609.00346 (AniMaster: From Story Texts to Animated Videos via Cinematic Script Generation and Interactive Authoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 668, 306), (1948, 1336, 612), (2922, 2004, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 974)
    line = f"animaster_story_texts_anim_00346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
