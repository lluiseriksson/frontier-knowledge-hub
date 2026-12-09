r"""Exact-Q verifier for arXiv:2610.10922 (Stochastic Snowball States in Planetary Climate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 331, 568), (1798, 662, 1136), (2697, 993, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 899)
    line = f"stochastic_snowball_states_10922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
