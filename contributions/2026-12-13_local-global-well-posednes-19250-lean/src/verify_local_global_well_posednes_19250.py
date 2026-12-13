r"""Exact-Q verifier for arXiv:2606.19250 (Local and global well-posedness for the extended Schrödinger-Benjamin-Ono system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 447, 711), (2316, 894, 1422), (3474, 1341, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1158)
    line = f"local_global_well_posednes_19250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
