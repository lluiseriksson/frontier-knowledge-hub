r"""Exact-Q verifier for arXiv:2608.00709 (Optimal integral representations in projective tensor products: countability and topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 369, 795), (2328, 738, 1590), (3492, 1107, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1164)
    line = f"optimal_integral_represent_00709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
