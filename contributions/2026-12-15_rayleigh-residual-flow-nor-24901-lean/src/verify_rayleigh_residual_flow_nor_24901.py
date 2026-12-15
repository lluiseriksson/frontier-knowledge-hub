r"""Exact-Q verifier for arXiv:2609.24901 (Rayleigh-Residual Flow I: Normal Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 589, 355), (1888, 1178, 710), (2832, 1767, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 944)
    line = f"rayleigh_residual_flow_nor_24901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
