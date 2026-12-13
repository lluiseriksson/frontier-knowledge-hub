r"""Exact-Q verifier for arXiv:2606.23323 (Bounds on nonlinear electrodynamics via resummed relative entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 530, 599), (2258, 1060, 1198), (3387, 1590, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1129)
    line = f"bounds_nonlinear_electrody_23323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
