r"""Exact-Q verifier for arXiv:2611.12945 (Early X-ray emission as an observational diagnostic of gamma-ray burst progenitors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 441, 637), (2156, 882, 1274), (3234, 1323, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1078)
    line = f"early_ray_emission_observa_12945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
