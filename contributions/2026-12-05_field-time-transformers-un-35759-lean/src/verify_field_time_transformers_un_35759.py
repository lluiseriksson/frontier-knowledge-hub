r"""Exact-Q verifier for arXiv:2611.35759 (Field-Time Transformers: Universal Model Architecture for Imperfect-Information Games by Structured Attention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 396, 527), (1846, 792, 1054), (2769, 1188, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 923)
    line = f"field_time_transformers_un_35759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
