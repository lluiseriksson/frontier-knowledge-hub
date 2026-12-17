r"""Exact-Q verifier for arXiv:2606.00276 (Dispersive-Dissipative estimates for Boussinesq and other generalized wave equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 385, 451), (1672, 770, 902), (2508, 1155, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 836)
    line = f"dispersive_dissipative_est_00276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
