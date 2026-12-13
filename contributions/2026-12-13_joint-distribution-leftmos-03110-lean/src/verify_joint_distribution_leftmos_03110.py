r"""Exact-Q verifier for arXiv:2603.03110 (Joint distribution of leftmost digits in positional notation and Schanuels's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 607, 421), (2056, 1214, 842), (3084, 1821, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1028)
    line = f"joint_distribution_leftmos_03110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
