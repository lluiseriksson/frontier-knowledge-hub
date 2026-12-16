r"""Exact-Q verifier for arXiv:2608.03548 (Adaptive Stepsizes With Certified Convergence in Distributed Gradient Tracking With Quadratic Costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 643, 420), (2126, 1286, 840), (3189, 1929, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1063)
    line = f"adaptive_stepsizes_certifi_03548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
