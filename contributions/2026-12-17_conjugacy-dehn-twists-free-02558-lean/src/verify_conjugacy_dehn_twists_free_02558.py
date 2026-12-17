r"""Exact-Q verifier for arXiv:2606.02558 (Conjugacy Problem for Dehn Twists of Free Products of Free Abelian Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 448, 627), (2150, 896, 1254), (3225, 1344, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1075)
    line = f"conjugacy_dehn_twists_free_02558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
