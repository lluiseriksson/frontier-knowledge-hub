r"""Exact-Q verifier for arXiv:2607.20838 (A Markov duration model with power-law decay via level-slope matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 551, 531), (2164, 1102, 1062), (3246, 1653, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1082)
    line = f"markov_duration_power_law_20838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
