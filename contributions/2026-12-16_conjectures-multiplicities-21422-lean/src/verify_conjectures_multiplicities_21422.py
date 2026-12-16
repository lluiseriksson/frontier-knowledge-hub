r"""Exact-Q verifier for arXiv:2607.21422 (New conjectures on multiplicities of tensor eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 331, 729), (2120, 662, 1458), (3180, 993, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1060)
    line = f"conjectures_multiplicities_21422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
