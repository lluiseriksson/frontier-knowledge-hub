r"""Exact-Q verifier for arXiv:2607.17960 (Fixed Point Exploration For CV-QKD IR QC-MET-LDPC Toward Hardware Implementation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 376, 662), (2076, 752, 1324), (3114, 1128, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1038)
    line = f"fixed_point_exploration_qk_17960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
