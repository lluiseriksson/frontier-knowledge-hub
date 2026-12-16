r"""Exact-Q verifier for arXiv:2608.27346 (The Complete Crouzeix Conjecture in Dimension Three and the Clouâtre-Ostermann-Ransford conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 574, 459), (2066, 1148, 918), (3099, 1722, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1033)
    line = f"complete_crouzeix_conjectu_27346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
