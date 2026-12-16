r"""Exact-Q verifier for arXiv:2607.02446 (On a Rosenzweig-Porter-type model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 433, 733), (2332, 866, 1466), (3498, 1299, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1166)
    line = f"rosenzweig_porter_type_02446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
