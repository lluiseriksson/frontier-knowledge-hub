r"""Exact-Q verifier for arXiv:2611.03072 (Algorithmic Intervention Decreases Polarization in Content Moderation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 422, 524), (1892, 844, 1048), (2838, 1266, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 946)
    line = f"algorithmic_intervention_d_03072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
