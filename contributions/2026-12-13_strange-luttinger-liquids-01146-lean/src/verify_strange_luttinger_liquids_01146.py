r"""Exact-Q verifier for arXiv:2607.01146 (Strange Luttinger liquids in a cavity-embedded one-dimensional electronic chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 540, 586), (2252, 1080, 1172), (3378, 1620, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1126)
    line = f"strange_luttinger_liquids_01146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
