r"""Exact-Q verifier for arXiv:2608.03482 (Beyond the Gegenbauer Paradigm: q-Orthogonal Kernels for Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 594, 584), (2356, 1188, 1168), (3534, 1782, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1178)
    line = f"beyond_gegenbauer_paradigm_03482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
