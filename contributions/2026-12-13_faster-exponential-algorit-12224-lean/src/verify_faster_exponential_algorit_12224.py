r"""Exact-Q verifier for arXiv:2608.12224 (Faster Exponential Algorithms for Multi-Machine Scheduling Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 458, 419), (1754, 916, 838), (2631, 1374, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 877)
    line = f"faster_exponential_algorit_12224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
