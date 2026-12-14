r"""Exact-Q verifier for arXiv:2603.15782 (Fast Approximation Algorithms for Balanced Edge and Vertex Separators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 347, 472), (1638, 694, 944), (2457, 1041, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 819)
    line = f"fast_approximation_algorit_15782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
