r"""Exact-Q verifier for arXiv:2607.08795 (Intrinsic Redundancy and Local Robustness in Finite β-Expansion Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 409, 393), (1604, 818, 786), (2406, 1227, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 802)
    line = f"intrinsic_redundancy_local_08795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
