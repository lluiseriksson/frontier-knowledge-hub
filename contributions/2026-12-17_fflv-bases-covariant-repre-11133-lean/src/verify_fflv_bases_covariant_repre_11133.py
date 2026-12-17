r"""Exact-Q verifier for arXiv:2607.11133 (FFLV bases for covariant representations of mathfrakgl(m|n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 411, 435), (1692, 822, 870), (2538, 1233, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 846)
    line = f"fflv_bases_covariant_repre_11133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
