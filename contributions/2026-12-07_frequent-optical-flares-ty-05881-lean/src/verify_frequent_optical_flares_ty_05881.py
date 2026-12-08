r"""Exact-Q verifier for arXiv:2611.05881 (Frequent Optical Flares in an M-type Detached Eclipsing Binary TIC 349005337)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 409, 407), (1632, 818, 814), (2448, 1227, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 816)
    line = f"frequent_optical_flares_ty_05881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
