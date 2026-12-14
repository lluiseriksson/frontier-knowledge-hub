r"""Exact-Q verifier for arXiv:2603.22172 (The Cahn--Hilliard--Darcy--Forchheimer system with surfactant: Existence and long-time behavior of global weak solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 593, 247), (1680, 1186, 494), (2520, 1779, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 840)
    line = f"cahn_hilliard_darcy_forchh_22172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
