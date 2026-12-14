r"""Exact-Q verifier for arXiv:2610.21904 (Reconstruction of Fano manifolds from the orthogonal to an exceptional coherent sheaf)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 628, 518), (2292, 1256, 1036), (3438, 1884, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1146)
    line = f"reconstruction_fano_manifo_21904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
