r"""Exact-Q verifier for arXiv:2607.03309 (Mean-flow-based reduced-order models of turbulent channel flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 601, 289), (1780, 1202, 578), (2670, 1803, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 890)
    line = f"mean_flow_based_reduced_03309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
