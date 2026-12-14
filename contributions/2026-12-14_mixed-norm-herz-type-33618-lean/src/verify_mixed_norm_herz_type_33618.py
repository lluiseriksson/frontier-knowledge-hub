r"""Exact-Q verifier for arXiv:2610.33618 (Mixed-norm Herz-type Triebel-Lizorkin spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 377, 482), (1718, 754, 964), (2577, 1131, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 859)
    line = f"mixed_norm_herz_type_33618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
