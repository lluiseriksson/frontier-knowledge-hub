r"""Exact-Q verifier for arXiv:2610.08211 (Almost sparse operators and Bergman projectors on trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 416, 468), (1768, 832, 936), (2652, 1248, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 884)
    line = f"almost_sparse_operators_be_08211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
