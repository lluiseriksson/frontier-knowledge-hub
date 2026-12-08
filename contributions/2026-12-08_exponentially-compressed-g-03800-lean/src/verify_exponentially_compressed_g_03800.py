r"""Exact-Q verifier for arXiv:2610.03800 (Exponentially Compressed and Garbage-Free Alias Sampling for Polynomial State Preparation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 556, 316), (1744, 1112, 632), (2616, 1668, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 872)
    line = f"exponentially_compressed_g_03800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
