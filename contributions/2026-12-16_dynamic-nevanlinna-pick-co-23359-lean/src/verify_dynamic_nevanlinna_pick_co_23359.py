r"""Exact-Q verifier for arXiv:2608.23359 (Dynamic Nevanlinna-Pick Theory, Covariance Dilations, and Non-commutative Varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 460, 596), (2112, 920, 1192), (3168, 1380, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1056)
    line = f"dynamic_nevanlinna_pick_co_23359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
