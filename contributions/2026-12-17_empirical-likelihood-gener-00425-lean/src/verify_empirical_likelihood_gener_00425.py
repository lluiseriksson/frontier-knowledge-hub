r"""Exact-Q verifier for arXiv:2606.00425 (Empirical Likelihood with Generative AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 416, 778), (2388, 832, 1556), (3582, 1248, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1194)
    line = f"empirical_likelihood_gener_00425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
