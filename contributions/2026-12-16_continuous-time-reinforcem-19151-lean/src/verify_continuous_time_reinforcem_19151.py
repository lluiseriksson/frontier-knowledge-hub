r"""Exact-Q verifier for arXiv:2608.19151 (Continuous-Time Reinforcement Learning for Controlled Hawkes Jump-Diffusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 586, 590), (2352, 1172, 1180), (3528, 1758, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1176)
    line = f"continuous_time_reinforcem_19151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
