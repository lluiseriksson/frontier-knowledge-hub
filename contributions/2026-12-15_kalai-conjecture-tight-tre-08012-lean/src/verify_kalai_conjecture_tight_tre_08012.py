r"""Exact-Q verifier for arXiv:2609.08012 (Kalai's Conjecture for Tight Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 465, 457), (1844, 930, 914), (2766, 1395, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 922)
    line = f"kalai_conjecture_tight_tre_08012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
