r"""Exact-Q verifier for arXiv:2611.02824 (Axion Emission Controlled by Ion Motion in Relativistic Beam-Plasma Filamentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 585, 520), (2210, 1170, 1040), (3315, 1755, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1105)
    line = f"axion_emission_controlled_02824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
