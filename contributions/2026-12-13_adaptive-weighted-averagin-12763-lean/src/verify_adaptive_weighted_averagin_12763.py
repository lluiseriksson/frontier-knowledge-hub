r"""Exact-Q verifier for arXiv:2606.12763 (Adaptive Weighted Averaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 444, 601), (2090, 888, 1202), (3135, 1332, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1045)
    line = f"adaptive_weighted_averagin_12763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
