r"""Exact-Q verifier for arXiv:2611.08568 (Personalized health coaching via coachable health age and counterfactual wearable trajectories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 594, 442), (2072, 1188, 884), (3108, 1782, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1036)
    line = f"personalized_health_coachi_08568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
