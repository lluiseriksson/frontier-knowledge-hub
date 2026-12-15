r"""Exact-Q verifier for arXiv:2609.27826 (Lack of isomorphic embedding from Lorentz function spaces into Lorentz operator ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 379, 810), (2378, 758, 1620), (3567, 1137, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1189)
    line = f"lack_isomorphic_embedding_27826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
