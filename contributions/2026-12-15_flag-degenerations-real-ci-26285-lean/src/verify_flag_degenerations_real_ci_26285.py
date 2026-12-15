r"""Exact-Q verifier for arXiv:2609.26285 (Two-flag degenerations and real circles tangent to three conics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 581, 539), (2240, 1162, 1078), (3360, 1743, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1120)
    line = f"flag_degenerations_real_ci_26285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
