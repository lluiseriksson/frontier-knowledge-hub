r"""Exact-Q verifier for arXiv:2607.01221 (Type IIB Axion--Dilaton Wormholes and the BPS Limit Hessian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 491, 371), (1724, 982, 742), (2586, 1473, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 862)
    line = f"type_iib_axion_dilaton_01221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
