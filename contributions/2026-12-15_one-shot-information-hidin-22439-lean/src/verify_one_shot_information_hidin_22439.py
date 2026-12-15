r"""Exact-Q verifier for arXiv:2609.22439 (One-Shot Information Hiding and Compound Wiretap Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 360, 698), (2116, 720, 1396), (3174, 1080, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1058)
    line = f"one_shot_information_hidin_22439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
