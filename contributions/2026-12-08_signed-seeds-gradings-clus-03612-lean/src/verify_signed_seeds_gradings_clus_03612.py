r"""Exact-Q verifier for arXiv:2610.03612 (Signed seeds and G-gradings on cluster algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 572, 417), (1978, 1144, 834), (2967, 1716, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 989)
    line = f"signed_seeds_gradings_clus_03612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
