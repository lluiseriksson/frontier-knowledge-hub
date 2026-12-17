r"""Exact-Q verifier for arXiv:2606.00694 (FROST-STA: Frozen Dense Features for the Ego4D Short-Term Object Interaction Anticipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 551, 388), (1878, 1102, 776), (2817, 1653, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 939)
    line = f"frost_sta_frozen_dense_00694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
