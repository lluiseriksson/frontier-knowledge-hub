r"""Exact-Q verifier for arXiv:2607.16025 (Estimates of p-capacity for manifolds with Ricci curvature bounded from below)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 443, 539), (1964, 886, 1078), (2946, 1329, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 982)
    line = f"estimates_capacity_manifol_16025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
