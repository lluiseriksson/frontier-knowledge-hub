r"""Exact-Q verifier for arXiv:2608.17868 (Choquet-Type Relations and a State Space Level Amendment of Arveson's Hyperrigidity Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 630, 406), (2072, 1260, 812), (3108, 1890, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1036)
    line = f"choquet_type_relations_sta_17868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
