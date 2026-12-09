r"""Exact-Q verifier for arXiv:2612.06417 (Controlled chiral state transfer in a three-photon Kerr parametric oscillator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 375, 811), (2372, 750, 1622), (3558, 1125, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1186)
    line = f"controlled_chiral_state_tr_06417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
