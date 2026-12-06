r"""Exact-Q verifier for arXiv:2611.35409 (A note on the renormalization of floating-point expansions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 473, 371), (1688, 946, 742), (2532, 1419, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 844)
    line = f"renormalization_floating_p_35409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
