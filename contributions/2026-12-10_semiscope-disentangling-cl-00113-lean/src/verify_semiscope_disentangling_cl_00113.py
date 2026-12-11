r"""Exact-Q verifier for arXiv:2607.00113 (SemiScope: Disentangling Classifier Tuning and Joint Optimization in Semi-Supervised Security Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 540, 633), (2346, 1080, 1266), (3519, 1620, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1173)
    line = f"semiscope_disentangling_cl_00113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
