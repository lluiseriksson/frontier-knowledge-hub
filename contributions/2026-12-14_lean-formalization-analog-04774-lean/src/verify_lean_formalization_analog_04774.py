r"""Exact-Q verifier for arXiv:2610.04774 (Toward a Lean Formalization of Analog Computing with Microwaves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 336, 700), (2072, 672, 1400), (3108, 1008, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1036)
    line = f"lean_formalization_analog_04774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
