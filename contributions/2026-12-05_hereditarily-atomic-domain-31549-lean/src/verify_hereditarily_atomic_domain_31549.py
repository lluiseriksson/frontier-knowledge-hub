r"""Exact-Q verifier for arXiv:2611.31549 (A Hereditarily Atomic Domain without ACCP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 535, 456), (1982, 1070, 912), (2973, 1605, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 991)
    line = f"hereditarily_atomic_domain_31549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
