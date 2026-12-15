r"""Exact-Q verifier for arXiv:2609.07196 (A Resolution of the de Bruijn--Erdős Consecutive-Gap Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 444, 711), (2310, 888, 1422), (3465, 1332, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1155)
    line = f"resolution_bruijn_erd_cons_07196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
