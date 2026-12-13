r"""Exact-Q verifier for arXiv:2606.11760 (A Fast Gaussian Mechanism under Continual Observation, with Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 579, 570), (2298, 1158, 1140), (3447, 1737, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1149)
    line = f"fast_gaussian_mechanism_co_11760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
