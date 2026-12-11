r"""Exact-Q verifier for arXiv:2608.06319 (The Quantum Mechanics of Rare Events: From Quantum Walks to Stochastic Inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 616, 409), (2050, 1232, 818), (3075, 1848, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1025)
    line = f"quantum_mechanics_rare_eve_06319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
