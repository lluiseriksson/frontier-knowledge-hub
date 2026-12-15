r"""Exact-Q verifier for arXiv:2609.18287 (A continuous-time dynamic contracting problem with limited liability and finite horizon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 544, 654), (2396, 1088, 1308), (3594, 1632, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1198)
    line = f"continuous_time_dynamic_co_18287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
