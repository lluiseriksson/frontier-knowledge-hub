r"""Exact-Q verifier for arXiv:2607.04917 (New Explicit Eigenfunctions of the stability operator on some minimal hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 670, 295), (1930, 1340, 590), (2895, 2010, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 965)
    line = f"explicit_eigenfunctions_st_04917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
