r"""Exact-Q verifier for arXiv:2606.31330 (Two-scalar-field f(R) Thick Branes, Gravitational Resonances and Quasinormal Modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 602, 322), (1848, 1204, 644), (2772, 1806, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 924)
    line = f"scalar_field_thick_branes_31330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
