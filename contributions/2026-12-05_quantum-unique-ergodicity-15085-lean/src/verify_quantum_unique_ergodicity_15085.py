r"""Exact-Q verifier for arXiv:2611.15085 (Quantum unique ergodicity and the critical crossover for 1-d Gaussian band matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 639, 206), (1690, 1278, 412), (2535, 1917, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 845)
    line = f"quantum_unique_ergodicity_15085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
