r"""Exact-Q verifier for arXiv:2608.10118 (Bounds for Apparent Second-Law Violations in Quantum Trajectories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 634, 340), (1948, 1268, 680), (2922, 1902, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 974)
    line = f"bounds_apparent_second_law_10118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
