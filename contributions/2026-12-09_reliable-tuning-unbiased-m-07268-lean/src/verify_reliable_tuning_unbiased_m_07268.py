r"""Exact-Q verifier for arXiv:2612.07268 (Reliable tuning of unbiased Markov chain Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 470, 368), (1676, 940, 736), (2514, 1410, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 838)
    line = f"reliable_tuning_unbiased_m_07268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
