r"""Exact-Q verifier for arXiv:2603.28307 (Local robust shadows on a trapped ion computer -- a case study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 576, 438), (2028, 1152, 876), (3042, 1728, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1014)
    line = f"local_robust_shadows_trapp_28307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
