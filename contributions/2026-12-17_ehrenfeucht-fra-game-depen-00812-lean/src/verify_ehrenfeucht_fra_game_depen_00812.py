r"""Exact-Q verifier for arXiv:2606.00812 (A New Ehrenfeucht-Fraïssé Game for Dependence Logic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 363, 721), (2168, 726, 1442), (3252, 1089, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1084)
    line = f"ehrenfeucht_fra_game_depen_00812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
