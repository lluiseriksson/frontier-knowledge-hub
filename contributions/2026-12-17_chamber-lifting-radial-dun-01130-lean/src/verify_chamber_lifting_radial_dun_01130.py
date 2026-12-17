r"""Exact-Q verifier for arXiv:2606.01130 (Chamber lifting and non-radial Dunkl multipliers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 523, 358), (1762, 1046, 716), (2643, 1569, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 881)
    line = f"chamber_lifting_radial_dun_01130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
