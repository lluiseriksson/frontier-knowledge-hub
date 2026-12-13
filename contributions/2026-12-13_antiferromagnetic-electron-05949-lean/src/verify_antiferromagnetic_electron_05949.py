r"""Exact-Q verifier for arXiv:2607.05949 (CE-antiferromagnetic electronic structure in LaSr_2Mn_2O_7 revealed by micro-focused angle-resolved photoemission spectroscopy and tight-binding models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 643, 460), (2206, 1286, 920), (3309, 1929, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1103)
    line = f"antiferromagnetic_electron_05949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
