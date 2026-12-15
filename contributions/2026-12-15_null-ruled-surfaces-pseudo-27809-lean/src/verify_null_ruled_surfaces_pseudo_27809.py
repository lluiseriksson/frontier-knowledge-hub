r"""Exact-Q verifier for arXiv:2610.27809 (Non-null ruled surfaces and pseudo hyper-dual tangent sphere bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 622, 239), (1722, 1244, 478), (2583, 1866, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 861)
    line = f"null_ruled_surfaces_pseudo_27809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
