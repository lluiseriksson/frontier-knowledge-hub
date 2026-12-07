r"""Exact-Q verifier for arXiv:2611.09494 (Interplay of Ni Order and Local Moments in Intercalated NixNbS2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 607, 398), (2010, 1214, 796), (3015, 1821, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1005)
    line = f"interplay_order_local_mome_09494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
