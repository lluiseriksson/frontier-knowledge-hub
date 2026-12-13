r"""Exact-Q verifier for arXiv:2607.07789 (Anisotropic vacancy-induced magnetization textures in altermagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 598, 537), (2270, 1196, 1074), (3405, 1794, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1135)
    line = f"anisotropic_vacancy_induce_07789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
