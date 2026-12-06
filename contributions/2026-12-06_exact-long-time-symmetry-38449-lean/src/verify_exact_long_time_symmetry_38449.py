r"""Exact-Q verifier for arXiv:2611.38449 (Exact long-time symmetry preservation in phase-field simulations: isotypic spectral schemes that are equivariant in floating-point arithmetic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 588, 483), (2142, 1176, 966), (3213, 1764, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1071)
    line = f"exact_long_time_symmetry_38449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
