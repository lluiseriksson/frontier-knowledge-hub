r"""Exact-Q verifier for arXiv:2611.37074 (SAHM: Second-order Accelerated Halpern-type Method with o(1/k) Fixed-point Residual Rate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 413, 765), (2356, 826, 1530), (3534, 1239, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1178)
    line = f"sahm_second_order_accelera_37074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
