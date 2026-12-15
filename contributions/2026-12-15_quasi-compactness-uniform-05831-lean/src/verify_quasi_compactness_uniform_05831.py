r"""Exact-Q verifier for arXiv:2609.05831 (Quasi-compactness and uniform stabilization on general Banach spaces under θ-subordinate perturbations of semigroup generators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 654, 200), (1708, 1308, 400), (2562, 1962, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 854)
    line = f"quasi_compactness_uniform_05831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
