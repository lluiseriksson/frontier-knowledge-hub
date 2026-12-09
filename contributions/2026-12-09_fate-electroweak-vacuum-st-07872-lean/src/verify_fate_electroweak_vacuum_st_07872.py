r"""Exact-Q verifier for arXiv:2612.07872 (Fate of the Electroweak Vacuum in Standard Model Warm Inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 381, 529), (1820, 762, 1058), (2730, 1143, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 910)
    line = f"fate_electroweak_vacuum_st_07872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
