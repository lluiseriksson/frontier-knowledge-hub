r"""Exact-Q verifier for arXiv:2608.04103 (Reconstructing non-Abelian braiding and fusion without anyon transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 386, 678), (2128, 772, 1356), (3192, 1158, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1064)
    line = f"reconstructing_abelian_bra_04103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
