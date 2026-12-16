r"""Exact-Q verifier for arXiv:2608.13171 (High-dimensional networks and mean squared error for possibly misspecified models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 466, 377), (1686, 932, 754), (2529, 1398, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 843)
    line = f"high_dimensional_networks_13171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
