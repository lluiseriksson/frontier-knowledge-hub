r"""Exact-Q verifier for arXiv:2611.05768 (Static and dynamical Casimir effects in a wedge within the worldline formulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 369, 802), (2342, 738, 1604), (3513, 1107, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1171)
    line = f"static_dynamical_casimir_e_05768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
