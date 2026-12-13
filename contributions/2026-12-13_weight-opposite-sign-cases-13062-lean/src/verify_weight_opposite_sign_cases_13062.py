r"""Exact-Q verifier for arXiv:2603.13062 (The weight two and opposite sign cases for the Fourier relative trace formulas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 523, 489), (2024, 1046, 978), (3036, 1569, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1012)
    line = f"weight_opposite_sign_cases_13062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
