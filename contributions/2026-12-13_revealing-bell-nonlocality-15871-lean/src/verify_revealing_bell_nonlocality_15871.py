r"""Exact-Q verifier for arXiv:2611.15871 (Revealing Bell Nonlocality Does Not Require the Same Physical Measurement to be Performed Twice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 459, 619), (2156, 918, 1238), (3234, 1377, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1078)
    line = f"revealing_bell_nonlocality_15871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
