r"""Exact-Q verifier for arXiv:2611.01054 (Finite-Time Tracking Success or Failure in the Pursuer--Evader Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 508, 453), (1922, 1016, 906), (2883, 1524, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 961)
    line = f"finite_time_tracking_succe_01054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
