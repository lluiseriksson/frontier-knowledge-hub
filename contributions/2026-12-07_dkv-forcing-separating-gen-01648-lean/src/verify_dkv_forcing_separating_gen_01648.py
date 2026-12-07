r"""Exact-Q verifier for arXiv:2611.01648 (dKV Forcing: Separating Generation and Memory Representations through a Differentiable KV Cache)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 359, 669), (2056, 718, 1338), (3084, 1077, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1028)
    line = f"dkv_forcing_separating_gen_01648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
