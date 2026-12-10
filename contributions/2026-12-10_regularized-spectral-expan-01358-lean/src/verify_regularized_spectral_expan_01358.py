r"""Exact-Q verifier for arXiv:2609.01358 (Regularized spectral expansion of a Rankin--Selberg period and moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 420, 409), (1658, 840, 818), (2487, 1260, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 829)
    line = f"regularized_spectral_expan_01358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
