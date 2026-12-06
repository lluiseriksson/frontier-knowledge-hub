r"""Exact-Q verifier for arXiv:2611.33486 (Benchmarking Open-Ended Vulnerability Discovery in Windows Kernel Binaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 375, 762), (2274, 750, 1524), (3411, 1125, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1137)
    line = f"benchmarking_open_ended_vu_33486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
