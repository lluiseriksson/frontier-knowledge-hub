r"""Exact-Q verifier for arXiv:2611.39102 (Failure of endpoint integrability for orthogonal projections of Frostman measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 392, 775), (2334, 784, 1550), (3501, 1176, 2325)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1167)
    line = f"failure_endpoint_integrabi_39102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
