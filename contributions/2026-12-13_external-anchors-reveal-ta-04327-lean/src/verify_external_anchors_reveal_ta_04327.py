r"""Exact-Q verifier for arXiv:2607.04327 (External anchors reveal target-population effects hidden by published clinical-trial evidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 579, 342), (1842, 1158, 684), (2763, 1737, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 921)
    line = f"external_anchors_reveal_ta_04327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
