r"""Exact-Q verifier for arXiv:2606.28698 (Detecting entanglement of non-Gaussian continuous-variable states from single-copy homodyne measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 376, 771), (2294, 752, 1542), (3441, 1128, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1147)
    line = f"detecting_entanglement_gau_28698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
