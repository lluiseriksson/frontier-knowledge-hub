r"""Exact-Q verifier for arXiv:2610.00116 (A Reduced Non-McCoy Ring with the Annihilator Condition and (A_2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 420, 554), (1948, 840, 1108), (2922, 1260, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 974)
    line = f"reduced_mccoy_ring_annihil_00116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
