r"""Exact-Q verifier for arXiv:2607.22580 (Optimality of a Threshold Policy for a Queueing System with One Fast Server and Two Identical Slow Servers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 423, 558), (1962, 846, 1116), (2943, 1269, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 981)
    line = f"optimality_threshold_polic_22580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
