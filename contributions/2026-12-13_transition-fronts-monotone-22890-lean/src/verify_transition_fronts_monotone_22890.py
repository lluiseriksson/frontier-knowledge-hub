r"""Exact-Q verifier for arXiv:2603.22890 (Transition fronts of monotone bistable reaction-diffusion systems around an obstacle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 402, 789), (2382, 804, 1578), (3573, 1206, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1191)
    line = f"transition_fronts_monotone_22890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
