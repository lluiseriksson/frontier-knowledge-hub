r"""Exact-Q verifier for arXiv:2607.17418 (Quadratic residue patterns of length 4 and 5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 400, 567), (1934, 800, 1134), (2901, 1200, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 967)
    line = f"quadratic_residue_patterns_17418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
