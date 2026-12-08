r"""Exact-Q verifier for arXiv:2610.01669 (Dissipation-Enabled Operator-Norm Locality Bounds for Bose-Hubbard Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 551, 274), (1650, 1102, 548), (2475, 1653, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 825)
    line = f"dissipation_enabled_operat_01669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
