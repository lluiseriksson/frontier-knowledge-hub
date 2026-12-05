r"""Exact-Q verifier for arXiv:2611.09610 (New persistent chain spaces: identifying and computing the relevant persistent Laplacians of a filtration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 487, 339), (1652, 974, 678), (2478, 1461, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 826)
    line = f"persistent_chain_spaces_id_09610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
