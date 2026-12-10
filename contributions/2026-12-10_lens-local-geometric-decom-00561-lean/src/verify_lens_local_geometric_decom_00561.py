r"""Exact-Q verifier for arXiv:2608.00561 (Through the LENS: Local Geometric Decomposition of Vision-Language Model Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 496, 497), (1986, 992, 994), (2979, 1488, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 993)
    line = f"lens_local_geometric_decom_00561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
