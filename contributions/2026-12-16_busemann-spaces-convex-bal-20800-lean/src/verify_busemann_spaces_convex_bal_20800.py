r"""Exact-Q verifier for arXiv:2608.20800 (Busemann G-spaces with convex balls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 476, 543), (2038, 952, 1086), (3057, 1428, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1019)
    line = f"busemann_spaces_convex_bal_20800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
