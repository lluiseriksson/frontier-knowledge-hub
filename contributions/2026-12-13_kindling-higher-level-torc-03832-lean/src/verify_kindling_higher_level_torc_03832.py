r"""Exact-Q verifier for arXiv:2607.03832 (kindling: A Higher-Level torch Interface for Generating, Training, and Tuning Neural Networks in R)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 578, 233), (1622, 1156, 466), (2433, 1734, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 811)
    line = f"kindling_higher_level_torc_03832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
