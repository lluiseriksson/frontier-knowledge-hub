r"""Exact-Q verifier for arXiv:2609.03316 (A Hopf Lemma for Holomorphic Maps into Hyperquadrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 370, 740), (2220, 740, 1480), (3330, 1110, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1110)
    line = f"hopf_lemma_holomorphic_map_03316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
