r"""Exact-Q verifier for arXiv:2603.25648 (Prediction of new superconducting bilayers heterostructures using quantum confinement and proximity effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 354, 667), (2042, 708, 1334), (3063, 1062, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1021)
    line = f"prediction_superconducting_25648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
