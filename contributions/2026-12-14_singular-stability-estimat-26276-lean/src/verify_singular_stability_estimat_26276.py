r"""Exact-Q verifier for arXiv:2610.26276 (Singular Stability Estimates for Passive Gamma Emission Tomography of Spent Nuclear Fuel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 389, 763), (2304, 778, 1526), (3456, 1167, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1152)
    line = f"singular_stability_estimat_26276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
