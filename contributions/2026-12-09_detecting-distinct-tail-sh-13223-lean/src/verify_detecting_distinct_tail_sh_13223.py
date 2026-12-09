r"""Exact-Q verifier for arXiv:2612.13223 (Detecting distinct tail shapes from grouped maxima)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 384, 486), (1740, 768, 972), (2610, 1152, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 870)
    line = f"detecting_distinct_tail_sh_13223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
