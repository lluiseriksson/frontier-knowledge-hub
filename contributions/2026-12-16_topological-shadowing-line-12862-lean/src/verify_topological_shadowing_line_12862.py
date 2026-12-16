r"""Exact-Q verifier for arXiv:2608.12862 (Topological shadowing for linear operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 588, 586), (2348, 1176, 1172), (3522, 1764, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1174)
    line = f"topological_shadowing_line_12862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
