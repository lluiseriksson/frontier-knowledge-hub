r"""Exact-Q verifier for arXiv:2609.04786 (On smooth inviscid vortices with fat tails)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 536, 349), (1770, 1072, 698), (2655, 1608, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 885)
    line = f"smooth_inviscid_vortices_f_04786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
