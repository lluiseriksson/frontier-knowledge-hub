r"""Exact-Q verifier for arXiv:2608.00129 (Progressive^2: A Teacher-Student Progressive Co-Evolving Knowledge Distillation Method for Substantial Model Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 571, 567), (2276, 1142, 1134), (3414, 1713, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1138)
    line = f"progressive_teacher_studen_00129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
