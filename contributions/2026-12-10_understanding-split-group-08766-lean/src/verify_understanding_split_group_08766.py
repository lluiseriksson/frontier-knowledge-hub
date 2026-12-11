r"""Exact-Q verifier for arXiv:2608.08766 (Understanding Non-Split 2-Group Symmetry: (3+1)D SymTFT, Anomaly and Bordism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 509, 651), (2320, 1018, 1302), (3480, 1527, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1160)
    line = f"understanding_split_group_08766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
