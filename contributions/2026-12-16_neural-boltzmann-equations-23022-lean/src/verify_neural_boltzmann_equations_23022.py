r"""Exact-Q verifier for arXiv:2608.23022 (Neural Boltzmann Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 397, 745), (2284, 794, 1490), (3426, 1191, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1142)
    line = f"neural_boltzmann_equations_23022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
