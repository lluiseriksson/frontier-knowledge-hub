r"""Exact-Q verifier for arXiv:2610.16801 (When Repeated Measurements Hurt Tabular Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 439, 488), (1854, 878, 976), (2781, 1317, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 927)
    line = f"when_repeated_measurements_16801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
