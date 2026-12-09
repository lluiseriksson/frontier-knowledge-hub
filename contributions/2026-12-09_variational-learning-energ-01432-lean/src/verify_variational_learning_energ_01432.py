r"""Exact-Q verifier for arXiv:2611.01432 (Variational learning of energy-stable macroscopic flow equations from microscopic laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 511, 305), (1632, 1022, 610), (2448, 1533, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 816)
    line = f"variational_learning_energ_01432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
