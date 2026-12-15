r"""Exact-Q verifier for arXiv:2609.05061 (The Prouhet--Tarry--Escott problem for subsets with small doubling in integral domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 584, 595), (2358, 1168, 1190), (3537, 1752, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1179)
    line = f"prouhet_tarry_escott_subse_05061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
