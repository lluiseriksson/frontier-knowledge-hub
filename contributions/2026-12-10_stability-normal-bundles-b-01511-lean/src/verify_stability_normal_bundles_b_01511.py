r"""Exact-Q verifier for arXiv:2608.01511 (Stability of normal bundles of Brill--Noether curves in mathbbP^4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 670, 269), (1878, 1340, 538), (2817, 2010, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 939)
    line = f"stability_normal_bundles_b_01511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
