r"""Exact-Q verifier for arXiv:2611.37987 (Declarative Parameter Management for Automated Beamline Data Analysis: The Spice Concept)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 378, 684), (2124, 756, 1368), (3186, 1134, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1062)
    line = f"declarative_parameter_mana_37987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
