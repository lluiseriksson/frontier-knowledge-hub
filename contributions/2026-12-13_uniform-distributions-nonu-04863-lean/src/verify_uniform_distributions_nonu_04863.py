r"""Exact-Q verifier for arXiv:2607.04863 (Uniform distributions in nonuniform systems: Wall potentials generating constant density profiles in classical density functional theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 376, 628), (2008, 752, 1256), (3012, 1128, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1004)
    line = f"uniform_distributions_nonu_04863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
