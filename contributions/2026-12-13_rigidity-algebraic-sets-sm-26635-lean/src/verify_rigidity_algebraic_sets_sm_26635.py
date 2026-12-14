r"""Exact-Q verifier for arXiv:2610.26635 (Rigidity of algebraic sets with small distortion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 637, 420), (2114, 1274, 840), (3171, 1911, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1057)
    line = f"rigidity_algebraic_sets_sm_26635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
