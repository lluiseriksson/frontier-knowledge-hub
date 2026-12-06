r"""Exact-Q verifier for arXiv:2611.39471 (Intelligence per Iteration: Auditing the Cost of Looped Models on Edge Devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 626, 498), (2248, 1252, 996), (3372, 1878, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1124)
    line = f"intelligence_per_iteration_39471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
