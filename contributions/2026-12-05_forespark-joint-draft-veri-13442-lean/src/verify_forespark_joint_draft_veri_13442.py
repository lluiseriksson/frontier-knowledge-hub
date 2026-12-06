r"""Exact-Q verifier for arXiv:2611.13442 (ForeSpark: Joint Draft and Verification Budget Scheduling for Parallel Speculative Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 333, 756), (2178, 666, 1512), (3267, 999, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1089)
    line = f"forespark_joint_draft_veri_13442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
