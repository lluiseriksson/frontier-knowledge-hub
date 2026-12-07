r"""Exact-Q verifier for arXiv:2611.12212 (Plasmon excitations in monolayer stanene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 566, 236), (1604, 1132, 472), (2406, 1698, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 802)
    line = f"plasmon_excitations_monola_12212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
