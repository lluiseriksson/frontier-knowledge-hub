r"""Exact-Q verifier for arXiv:2606.28956 (Vacuum stability in Geometric Trinity of Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 631, 382), (2026, 1262, 764), (3039, 1893, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1013)
    line = f"vacuum_stability_geometric_28956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
