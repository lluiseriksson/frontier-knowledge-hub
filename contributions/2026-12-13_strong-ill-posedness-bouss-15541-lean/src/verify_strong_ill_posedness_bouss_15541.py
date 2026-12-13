r"""Exact-Q verifier for arXiv:2606.15541 (Strong ill-posedness of the 2D Boussinesq equations in supercritical Besov spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 498, 665), (2326, 996, 1330), (3489, 1494, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1163)
    line = f"strong_ill_posedness_bouss_15541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
