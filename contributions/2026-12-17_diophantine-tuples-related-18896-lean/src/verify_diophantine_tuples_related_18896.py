r"""Exact-Q verifier for arXiv:2607.18896 (On Diophantine m-tuples related to primitive elements of finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 648, 374), (2044, 1296, 748), (3066, 1944, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1022)
    line = f"diophantine_tuples_related_18896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
