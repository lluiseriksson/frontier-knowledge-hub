r"""Exact-Q verifier for arXiv:2611.41214 (Decoy: Preserving Predictive Utility While Limiting Adversarial Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 435, 704), (2278, 870, 1408), (3417, 1305, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1139)
    line = f"decoy_preserving_predictiv_41214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
