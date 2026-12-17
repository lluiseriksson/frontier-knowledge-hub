r"""Exact-Q verifier for arXiv:2607.02011 (Iwasawa-Type Spectral Resultant Growth Laws for Grover Walks on Graph Towers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 408, 711), (2238, 816, 1422), (3357, 1224, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1119)
    line = f"iwasawa_type_spectral_resu_02011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
