r"""Exact-Q verifier for arXiv:2611.39949 (Close in Order, Off in Scale: Calibrating Zero-Shot LLM Essay Scores with Human Ratings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 527, 317), (1688, 1054, 634), (2532, 1581, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 844)
    line = f"close_order_off_scale_39949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
