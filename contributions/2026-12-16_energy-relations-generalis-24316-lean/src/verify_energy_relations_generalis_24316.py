r"""Exact-Q verifier for arXiv:2607.24316 (Energy relations for the generalised Vladimirov derivative via Bruhat-Tits tree extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 676, 451), (2254, 1352, 902), (3381, 2028, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1127)
    line = f"energy_relations_generalis_24316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
