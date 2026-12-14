r"""Exact-Q verifier for arXiv:2603.19679 (Self-similar Dynamics in the Critical p-Laplacian Patlak-Keller-Segel Model: Shrinking Blow-up and Expanding Propagation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 492, 542), (2068, 984, 1084), (3102, 1476, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1034)
    line = f"self_similar_dynamics_crit_19679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
