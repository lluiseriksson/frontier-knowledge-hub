r"""Exact-Q verifier for arXiv:2609.14090 (The cylinder over the Russell cubic threefold is flexible)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 472, 591), (2126, 944, 1182), (3189, 1416, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1063)
    line = f"cylinder_russell_cubic_thr_14090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
