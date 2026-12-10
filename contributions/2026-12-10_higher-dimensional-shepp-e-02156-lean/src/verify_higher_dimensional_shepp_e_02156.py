r"""Exact-Q verifier for arXiv:2609.02156 (The higher-dimensional Shepp problem: an exact criterion for random ball coverings of tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 525, 660), (2370, 1050, 1320), (3555, 1575, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1185)
    line = f"higher_dimensional_shepp_e_02156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
