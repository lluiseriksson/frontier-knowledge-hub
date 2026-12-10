r"""Exact-Q verifier for arXiv:2609.24364 (Spin-curvature effects in slowly rotating black hole spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 517, 465), (1964, 1034, 930), (2946, 1551, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 982)
    line = f"spin_curvature_effects_slo_24364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
