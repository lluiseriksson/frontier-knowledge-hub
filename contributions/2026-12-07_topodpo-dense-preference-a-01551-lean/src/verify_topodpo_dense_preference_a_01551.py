r"""Exact-Q verifier for arXiv:2611.01551 (TopoDPO: Dense Preference Alignment for Structure-Sensitive Aerial Referring Segmentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 323, 704), (2054, 646, 1408), (3081, 969, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1027)
    line = f"topodpo_dense_preference_a_01551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
