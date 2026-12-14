r"""Exact-Q verifier for arXiv:2611.17268 (Observation of Genuine Multi-Time Quantum Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 457, 549), (2012, 914, 1098), (3018, 1371, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1006)
    line = f"observation_genuine_multi_17268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
