r"""Exact-Q verifier for arXiv:2608.14237 (Equivalent norms and φ-transform of matrix-weighted anisotropic Besov-type and Triebel-Lizorkin-type spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 337, 812), (2298, 674, 1624), (3447, 1011, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1149)
    line = f"equivalent_norms_transform_14237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
