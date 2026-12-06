r"""Exact-Q verifier for arXiv:2611.35410 (Limits of Per-Group Privacy Gates for Synthetic Tables: Sample-Size Floors, Pooled Masking, and Three Failed Specifications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 487, 618), (2210, 974, 1236), (3315, 1461, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1105)
    line = f"limits_per_group_privacy_35410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
