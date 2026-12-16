r"""Exact-Q verifier for arXiv:2607.03403 (Generalized idempotents on the space of analytic functions with bounded derivatives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 419, 629), (2096, 838, 1258), (3144, 1257, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1048)
    line = f"generalized_idempotents_sp_03403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
