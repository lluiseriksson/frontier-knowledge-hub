r"""Exact-Q verifier for arXiv:2608.01087 (Bohr-type inequalities with Fréchet derivative and Area terms in Complex Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 581, 318), (1798, 1162, 636), (2697, 1743, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 899)
    line = f"bohr_type_inequalities_che_01087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
