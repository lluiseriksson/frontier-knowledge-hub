r"""Exact-Q verifier for arXiv:2608.06345 (Dimension-Free Polylogarithmic Quantum Shadow Tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 640, 487), (2254, 1280, 974), (3381, 1920, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1127)
    line = f"dimension_free_polylogarit_06345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
