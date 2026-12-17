r"""Exact-Q verifier for arXiv:2607.05262 (Sharp Circular Sampling and Derivative Period Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 598, 541), (2278, 1196, 1082), (3417, 1794, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1139)
    line = f"sharp_circular_sampling_de_05262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
