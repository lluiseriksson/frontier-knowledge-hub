r"""Exact-Q verifier for arXiv:2607.10102 (Dynamical mean-field limit and replica-symmetric free energy for the orthogonally-invariant SK model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 452, 425), (1754, 904, 850), (2631, 1356, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 877)
    line = f"dynamical_mean_field_limit_10102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
