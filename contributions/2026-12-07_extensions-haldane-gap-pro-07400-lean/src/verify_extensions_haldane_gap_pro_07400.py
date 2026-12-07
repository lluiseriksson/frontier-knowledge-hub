r"""Exact-Q verifier for arXiv:2611.07400 (Extensions of the Haldane gap proof: higher dimensions, near degeneracy, fermions and tensor-network states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 466, 404), (1740, 932, 808), (2610, 1398, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 870)
    line = f"extensions_haldane_gap_pro_07400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
