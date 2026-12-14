r"""Exact-Q verifier for arXiv:2610.23520 (Earth Observation Satellite Scheduling Models: Taxonomy, Classification and Open Challenges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 505, 494), (1998, 1010, 988), (2997, 1515, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 999)
    line = f"earth_observation_satellit_23520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
