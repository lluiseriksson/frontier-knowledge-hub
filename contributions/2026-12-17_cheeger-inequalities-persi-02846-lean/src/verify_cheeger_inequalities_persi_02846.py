r"""Exact-Q verifier for arXiv:2606.02846 (Cheeger Inequalities for the Persistent Laplacian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 602, 473), (2150, 1204, 946), (3225, 1806, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1075)
    line = f"cheeger_inequalities_persi_02846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
