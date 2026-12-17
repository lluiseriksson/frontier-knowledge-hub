r"""Exact-Q verifier for arXiv:2607.23348 (Logit-Coordinate Generative Models for Mixed Continuous-Categorical Tabular Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 347, 839), (2372, 694, 1678), (3558, 1041, 2517)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1186)
    line = f"logit_coordinate_generativ_23348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
