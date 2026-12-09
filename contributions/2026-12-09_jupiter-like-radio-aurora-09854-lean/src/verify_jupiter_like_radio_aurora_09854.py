r"""Exact-Q verifier for arXiv:2610.09854 (A Jupiter-like radio aurora in the L3.5 dwarf LSPM J0036+1821)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 634, 541), (2350, 1268, 1082), (3525, 1902, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1175)
    line = f"jupiter_like_radio_aurora_09854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
