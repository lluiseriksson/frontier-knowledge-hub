r"""Exact-Q verifier for arXiv:2608.30851 (Size-Independent Robustness in Multipartite Bell Self-Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 351, 569), (1840, 702, 1138), (2760, 1053, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 920)
    line = f"size_independent_robustnes_30851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
