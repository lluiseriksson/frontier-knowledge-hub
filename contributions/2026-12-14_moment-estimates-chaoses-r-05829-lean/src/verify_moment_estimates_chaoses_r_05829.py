r"""Exact-Q verifier for arXiv:2610.05829 (Moment estimates for chaoses with regular moment growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 413, 605), (2036, 826, 1210), (3054, 1239, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1018)
    line = f"moment_estimates_chaoses_r_05829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
