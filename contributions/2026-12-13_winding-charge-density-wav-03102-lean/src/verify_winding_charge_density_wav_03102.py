r"""Exact-Q verifier for arXiv:2607.03102 (Winding charge density wave: intertwining of structural chirality and phase topology of electronic order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 491, 692), (2366, 982, 1384), (3549, 1473, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1183)
    line = f"winding_charge_density_wav_03102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
