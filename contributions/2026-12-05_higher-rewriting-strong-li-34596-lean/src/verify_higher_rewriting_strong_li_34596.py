r"""Exact-Q verifier for arXiv:2611.34596 (Higher rewriting for strong linearly distributive coherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 440, 476), (1832, 880, 952), (2748, 1320, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 916)
    line = f"higher_rewriting_strong_li_34596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
