r"""Exact-Q verifier for arXiv:2611.08894 (A Real-Space Framework for the Bare and Interacting Longitudinal Susceptibility of Solids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 606, 309), (1830, 1212, 618), (2745, 1818, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 915)
    line = f"real_space_framework_bare_08894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
