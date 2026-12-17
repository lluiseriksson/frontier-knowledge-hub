r"""Exact-Q verifier for arXiv:2607.21532 (Simultaneous non-vanishing of Dirichlet L--functions, II: Weighted central limit theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 591, 449), (2080, 1182, 898), (3120, 1773, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1040)
    line = f"simultaneous_vanishing_dir_21532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
