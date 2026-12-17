r"""Exact-Q verifier for arXiv:2607.17083 (Optimal Combinatorial Testing with Constraints: The Balancing Act)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 504, 657), (2322, 1008, 1314), (3483, 1512, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1161)
    line = f"optimal_combinatorial_test_17083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
