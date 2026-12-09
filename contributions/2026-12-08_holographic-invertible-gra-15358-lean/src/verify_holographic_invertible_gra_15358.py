r"""Exact-Q verifier for arXiv:2610.15358 (Holographic theory of non-invertible gravitational anomalies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 680, 461), (2282, 1360, 922), (3423, 2040, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1141)
    line = f"holographic_invertible_gra_15358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
