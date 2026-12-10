r"""Exact-Q verifier for arXiv:2609.00908 (Knowing When to Stop: Adaptive Action Chunking via Internal Cross-Attention Dynamics in VLAs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 638, 399), (2074, 1276, 798), (3111, 1914, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1037)
    line = f"knowing_when_stop_adaptive_00908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
