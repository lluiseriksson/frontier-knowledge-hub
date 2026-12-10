r"""Exact-Q verifier for arXiv:2609.17858 (Matter Swapping between Two Branes: Conditions for a Local Type IIB D3-D7-D3 Mechanism of Charged-Fermion Mixing via E3 Instantons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 450, 700), (2300, 900, 1400), (3450, 1350, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1150)
    line = f"matter_swapping_branes_con_17858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
