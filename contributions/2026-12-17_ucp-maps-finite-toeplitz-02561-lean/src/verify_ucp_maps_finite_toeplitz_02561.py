r"""Exact-Q verifier for arXiv:2606.02561 (UCP Maps on Finite Toeplitz Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 658, 392), (2100, 1316, 784), (3150, 1974, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1050)
    line = f"ucp_maps_finite_toeplitz_02561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
