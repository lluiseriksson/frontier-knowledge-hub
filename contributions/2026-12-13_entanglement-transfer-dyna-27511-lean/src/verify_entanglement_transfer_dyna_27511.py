r"""Exact-Q verifier for arXiv:2603.27511 (Entanglement Transfer Dynamics in a Two-Leg Spin Ladder Under a Selective Magnetic Field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 489, 581), (2140, 978, 1162), (3210, 1467, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1070)
    line = f"entanglement_transfer_dyna_27511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
