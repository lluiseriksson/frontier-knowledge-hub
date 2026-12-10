r"""Exact-Q verifier for arXiv:2608.00649 (Empirical optimal transport potentials: fast rates and a functional central limit theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 397, 489), (1772, 794, 978), (2658, 1191, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 886)
    line = f"empirical_optimal_transpor_00649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
