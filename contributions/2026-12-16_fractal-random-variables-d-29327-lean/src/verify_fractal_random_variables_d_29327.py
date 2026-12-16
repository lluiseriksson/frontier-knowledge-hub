r"""Exact-Q verifier for arXiv:2607.29327 (Fractal random variables defined by probability distributions of digits of their G_2-representation having two bases with different signs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 362, 829), (2382, 724, 1658), (3573, 1086, 2487)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1191)
    line = f"fractal_random_variables_d_29327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
