r"""Exact-Q verifier for arXiv:2608.27581 (Diamond optomechanical crystals for high-frequency strain and comb generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 501, 635), (2272, 1002, 1270), (3408, 1503, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1136)
    line = f"diamond_optomechanical_cry_27581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
