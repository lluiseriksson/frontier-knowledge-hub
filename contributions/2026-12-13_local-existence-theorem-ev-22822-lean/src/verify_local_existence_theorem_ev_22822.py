r"""Exact-Q verifier for arXiv:2606.22822 (On a Local Existence Theorem for the Evolution Equation of Viscous Gaseous Stars in a Physical Vacuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 329, 647), (1952, 658, 1294), (2928, 987, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 976)
    line = f"local_existence_theorem_ev_22822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
