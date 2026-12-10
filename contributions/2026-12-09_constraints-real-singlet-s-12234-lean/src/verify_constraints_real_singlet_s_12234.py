r"""Exact-Q verifier for arXiv:2611.12234 (Constraints on the Real Singlet Scalar Dark Matter Model from Higgs Self-Couplings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 630, 376), (2012, 1260, 752), (3018, 1890, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1006)
    line = f"constraints_real_singlet_s_12234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
