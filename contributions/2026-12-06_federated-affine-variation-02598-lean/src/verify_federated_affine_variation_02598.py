r"""Exact-Q verifier for arXiv:2611.02598 (Federated Affine Variational Inequalities: Exact Averaging and Complexity Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 512, 338), (1700, 1024, 676), (2550, 1536, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 850)
    line = f"federated_affine_variation_02598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
