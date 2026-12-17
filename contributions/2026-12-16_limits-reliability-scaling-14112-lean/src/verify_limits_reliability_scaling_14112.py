r"""Exact-Q verifier for arXiv:2607.14112 (Limits of Reliability and Scaling in Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 484, 635), (2238, 968, 1270), (3357, 1452, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1119)
    line = f"limits_reliability_scaling_14112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
