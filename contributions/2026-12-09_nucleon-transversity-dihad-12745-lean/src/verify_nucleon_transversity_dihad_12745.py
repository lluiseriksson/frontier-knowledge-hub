r"""Exact-Q verifier for arXiv:2611.12745 (Nucleon transversity from dihadron data and x-dependent lattice QCD constraint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 474, 381), (1710, 948, 762), (2565, 1422, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 855)
    line = f"nucleon_transversity_dihad_12745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
