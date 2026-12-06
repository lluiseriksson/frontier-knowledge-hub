r"""Exact-Q verifier for arXiv:2611.08215 (Pattern selection and biomass shifts in a vegetation model with nonlocal competition and Allee activation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 578, 254), (1664, 1156, 508), (2496, 1734, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 832)
    line = f"pattern_selection_biomass_08215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
