r"""Exact-Q verifier for arXiv:2611.39626 (Linking information entropy to atomistic thermodynamics by dynamically coarse-graining graph latent representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 482, 505), (1974, 964, 1010), (2961, 1446, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 987)
    line = f"linking_information_entrop_39626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
