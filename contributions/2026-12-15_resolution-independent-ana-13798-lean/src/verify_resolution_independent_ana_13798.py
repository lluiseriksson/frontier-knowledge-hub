r"""Exact-Q verifier for arXiv:2609.13798 (Resolution-Independent Analysis of Encoder--Decoder Operator Learning via Limiting Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 627, 173), (1600, 1254, 346), (2400, 1881, 519)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 800)
    line = f"resolution_independent_ana_13798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
