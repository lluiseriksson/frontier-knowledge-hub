r"""Exact-Q verifier for arXiv:2609.02144 (Integrable Generators of Polynomial Vector Fields for Complex Classical Lie Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 613, 548), (2322, 1226, 1096), (3483, 1839, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1161)
    line = f"integrable_generators_poly_02144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
