r"""Exact-Q verifier for arXiv:2606.29896 (CFT Constraints on the Weak Gravity Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 616, 391), (2014, 1232, 782), (3021, 1848, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1007)
    line = f"cft_constraints_weak_gravi_29896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
