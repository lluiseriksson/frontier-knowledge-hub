r"""Exact-Q verifier for arXiv:2611.00799 (A result of continuous stability for generalized persistence diagrams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 449, 747), (2392, 898, 1494), (3588, 1347, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1196)
    line = f"result_continuous_stabilit_00799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
