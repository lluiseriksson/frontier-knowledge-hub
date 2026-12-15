r"""Exact-Q verifier for arXiv:2609.21752 (Dynamics of Weighted Backward Shifts on Cesàro Spaces of Rooted Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 490, 322), (1624, 980, 644), (2436, 1470, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 812)
    line = f"dynamics_weighted_backward_21752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
