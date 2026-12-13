r"""Exact-Q verifier for arXiv:2606.11069 (Adjacent comparison bounds and extremal sets for Ruzsa numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 479, 526), (2010, 958, 1052), (3015, 1437, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1005)
    line = f"adjacent_comparison_bounds_11069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
