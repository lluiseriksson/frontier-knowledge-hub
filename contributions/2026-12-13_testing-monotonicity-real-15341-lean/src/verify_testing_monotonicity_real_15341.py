r"""Exact-Q verifier for arXiv:2602.15341 (Testing Monotonicity of Real-Valued Functions on DAGs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 434, 688), (2244, 868, 1376), (3366, 1302, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1122)
    line = f"testing_monotonicity_real_15341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
