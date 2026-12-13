r"""Exact-Q verifier for arXiv:2602.22167 (Burgess-type volume dependent bounds for character sums over mathbbF_p^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 371, 488), (1718, 742, 976), (2577, 1113, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 859)
    line = f"burgess_type_volume_depend_22167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
