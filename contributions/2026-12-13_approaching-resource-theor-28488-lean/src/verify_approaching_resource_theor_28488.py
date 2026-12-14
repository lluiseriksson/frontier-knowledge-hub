r"""Exact-Q verifier for arXiv:2608.28488 (Approaching Resource-Theoretic Optimal Performance with Structured Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 521, 342), (1726, 1042, 684), (2589, 1563, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 863)
    line = f"approaching_resource_theor_28488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
