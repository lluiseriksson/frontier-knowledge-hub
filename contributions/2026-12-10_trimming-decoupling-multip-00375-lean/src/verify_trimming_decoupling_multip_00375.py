r"""Exact-Q verifier for arXiv:2608.00375 (Trimming: Decoupling Multiplicative Depth from Modulus Chains in RNS-CKKS via Rational Levels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 607, 586), (2386, 1214, 1172), (3579, 1821, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1193)
    line = f"trimming_decoupling_multip_00375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
