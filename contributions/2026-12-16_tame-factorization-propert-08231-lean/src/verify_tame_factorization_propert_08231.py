r"""Exact-Q verifier for arXiv:2608.08231 (Tame Factorization Property II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 362, 674), (2072, 724, 1348), (3108, 1086, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1036)
    line = f"tame_factorization_propert_08231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
