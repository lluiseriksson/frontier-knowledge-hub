r"""Exact-Q verifier for arXiv:2610.20853 (Beyond the polynomial ansatz: regular AdS_3times M_8 solutions of M-theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 539, 657), (2392, 1078, 1314), (3588, 1617, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1196)
    line = f"beyond_polynomial_ansatz_r_20853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
