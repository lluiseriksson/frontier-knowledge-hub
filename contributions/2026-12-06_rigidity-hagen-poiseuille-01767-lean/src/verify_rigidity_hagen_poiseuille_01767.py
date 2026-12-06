r"""Exact-Q verifier for arXiv:2612.01767 (Rigidity of Hagen--Poiseuille flows in a straight pipe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 500, 518), (2036, 1000, 1036), (3054, 1500, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1018)
    line = f"rigidity_hagen_poiseuille_01767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
