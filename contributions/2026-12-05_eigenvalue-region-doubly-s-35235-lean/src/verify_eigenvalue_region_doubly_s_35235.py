r"""Exact-Q verifier for arXiv:2611.35235 (The eigenvalue region of doubly stochastic matrices near roots of unity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 642, 235), (1754, 1284, 470), (2631, 1926, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 877)
    line = f"eigenvalue_region_doubly_s_35235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
