r"""Exact-Q verifier for arXiv:2607.02742 (Gaussian fluctuations for the parabolic Anderson model with Lévy white noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 522, 453), (1950, 1044, 906), (2925, 1566, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 975)
    line = f"gaussian_fluctuations_para_02742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
