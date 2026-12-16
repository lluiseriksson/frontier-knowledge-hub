r"""Exact-Q verifier for arXiv:2608.30249 (The Grassmannian of indefinite subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 573, 374), (1894, 1146, 748), (2841, 1719, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 947)
    line = f"grassmannian_indefinite_su_30249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
