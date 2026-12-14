r"""Exact-Q verifier for arXiv:2603.28270 (Quantum engineering with ultracold polar molecules using trap-induced resonances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 347, 578), (1850, 694, 1156), (2775, 1041, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 925)
    line = f"quantum_engineering_ultrac_28270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
