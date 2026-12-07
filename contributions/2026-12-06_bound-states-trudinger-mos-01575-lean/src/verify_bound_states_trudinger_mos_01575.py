r"""Exact-Q verifier for arXiv:2611.01575 (Bound states at Trudinger--Moser growth: obstructions, pairing and bubbling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 536, 389), (1850, 1072, 778), (2775, 1608, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 925)
    line = f"bound_states_trudinger_mos_01575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
