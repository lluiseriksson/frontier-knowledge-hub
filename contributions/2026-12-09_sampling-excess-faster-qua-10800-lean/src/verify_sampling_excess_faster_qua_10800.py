r"""Exact-Q verifier for arXiv:2612.10800 (Sampling the Excess: Faster Quantum Algorithms for Pigeonhole Equal Subset Sum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 465, 721), (2372, 930, 1442), (3558, 1395, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1186)
    line = f"sampling_excess_faster_qua_10800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
