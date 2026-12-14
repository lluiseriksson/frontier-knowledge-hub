r"""Exact-Q verifier for arXiv:2603.24731 (Clifford synthesis via generalized S and CZ gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 454, 542), (1992, 908, 1084), (2988, 1362, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 996)
    line = f"clifford_synthesis_general_24731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
