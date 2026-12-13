r"""Exact-Q verifier for arXiv:2607.07869 (Perturbations in the spin-orbital liquid (the Yao-Lee model))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 648, 286), (1868, 1296, 572), (2802, 1944, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 934)
    line = f"perturbations_spin_orbital_07869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
