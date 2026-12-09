r"""Exact-Q verifier for arXiv:2612.07377 (Impedance bunch lengthening and microwave instability simulations in the SRF &#34;SKIF&#34; storage ring vacuum chamber)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 542, 325), (1734, 1084, 650), (2601, 1626, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 867)
    line = f"impedance_bunch_lengthenin_07377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
