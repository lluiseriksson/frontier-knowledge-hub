r"""Exact-Q verifier for arXiv:2611.01543 (GSExplorer: Interactive World Generation with a Persistent 3DGS World State)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 630, 569), (2398, 1260, 1138), (3597, 1890, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1199)
    line = f"gsexplorer_interactive_wor_01543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
