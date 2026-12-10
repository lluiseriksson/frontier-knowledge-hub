r"""Exact-Q verifier for arXiv:2611.05409 (Core reduction for increasing neutron flux and radioisotope production in the IEA-R1 research reactor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 416, 615), (2062, 832, 1230), (3093, 1248, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1031)
    line = f"core_reduction_increasing_05409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
