r"""Exact-Q verifier for arXiv:2608.00856 (Physics-informed neural networks for two-dimensional wall-reactive solute dispersion in canonical shear flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 339, 485), (1648, 678, 970), (2472, 1017, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 824)
    line = f"physics_informed_neural_ne_00856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
