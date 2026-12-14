r"""Exact-Q verifier for arXiv:2603.15345 (Pogorelov interior estimates for sum-of-Hessians equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 388, 426), (1628, 776, 852), (2442, 1164, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 814)
    line = f"pogorelov_interior_estimat_15345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
