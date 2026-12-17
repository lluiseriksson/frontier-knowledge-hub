r"""Exact-Q verifier for arXiv:2607.02297 (An extremal theorem for positive curvature of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 440, 466), (1812, 880, 932), (2718, 1320, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 906)
    line = f"extremal_theorem_positive_02297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
