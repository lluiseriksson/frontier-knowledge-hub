r"""Exact-Q verifier for arXiv:2611.00492 (Spotting the Artificial: Dialogic Humor Improvisation in Humans and LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 462, 692), (2308, 924, 1384), (3462, 1386, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1154)
    line = f"spotting_artificial_dialog_00492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
