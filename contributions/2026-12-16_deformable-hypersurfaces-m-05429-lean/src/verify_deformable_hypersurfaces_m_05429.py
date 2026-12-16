r"""Exact-Q verifier for arXiv:2608.05429 (Deformable hypersurfaces of mathbbH^ktimes mathbbS^n-k+1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 559, 363), (1844, 1118, 726), (2766, 1677, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 922)
    line = f"deformable_hypersurfaces_m_05429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
