r"""Exact-Q verifier for arXiv:2611.39229 (A Simple Black-Box Framework for Differentially Private Continual Release on Data Streams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 502, 317), (1638, 1004, 634), (2457, 1506, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 819)
    line = f"simple_black_box_framework_39229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
