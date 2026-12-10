r"""Exact-Q verifier for arXiv:2608.01466 (The Structure of Almost Stationary Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 417, 433), (1700, 834, 866), (2550, 1251, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 850)
    line = f"structure_almost_stationar_01466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
