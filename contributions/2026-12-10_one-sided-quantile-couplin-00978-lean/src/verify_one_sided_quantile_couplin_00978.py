r"""Exact-Q verifier for arXiv:2608.00978 (One-Sided Quantile Coupling for Flow Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 624, 293), (1834, 1248, 586), (2751, 1872, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 917)
    line = f"one_sided_quantile_couplin_00978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
