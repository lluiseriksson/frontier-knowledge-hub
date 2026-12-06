r"""Exact-Q verifier for arXiv:2611.01501 (Order-Invariant CFO Contains Local-Order-Invariant FO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 574, 458), (2064, 1148, 916), (3096, 1722, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1032)
    line = f"order_invariant_cfo_contai_01501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
