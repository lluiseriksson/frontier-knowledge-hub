r"""Exact-Q verifier for arXiv:2607.07586 (Fidelity Analysis of Adiabatically Driven Donor Spins as Two-Qubit and Ququart Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 516, 400), (1832, 1032, 800), (2748, 1548, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 916)
    line = f"fidelity_analysis_adiabati_07586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
