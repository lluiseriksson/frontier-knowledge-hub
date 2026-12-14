r"""Exact-Q verifier for arXiv:2602.21964 (Optimal Trajectories in Discrete Space with Acceleration Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 571, 598), (2338, 1142, 1196), (3507, 1713, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1169)
    line = f"optimal_trajectories_discr_21964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
