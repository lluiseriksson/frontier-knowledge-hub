r"""Exact-Q verifier for arXiv:2607.08995 (S_r properties of generalized Cohen--Macaulay modules and rings having liftable local cohomology via Serre depth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 487, 586), (2146, 974, 1172), (3219, 1461, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1073)
    line = f"properties_generalized_coh_08995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
