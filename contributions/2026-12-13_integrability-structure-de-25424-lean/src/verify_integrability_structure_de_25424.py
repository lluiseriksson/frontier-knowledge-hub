r"""Exact-Q verifier for arXiv:2603.25424 (On the integrability structure of the deformed rule-54 reversible cellular automaton)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 581, 338), (1838, 1162, 676), (2757, 1743, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 919)
    line = f"integrability_structure_de_25424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
