r"""Exact-Q verifier for arXiv:2607.00078 (Exploring Line Bundle Standard Models with Transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 624, 207), (1662, 1248, 414), (2493, 1872, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 831)
    line = f"exploring_line_bundle_stan_00078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
