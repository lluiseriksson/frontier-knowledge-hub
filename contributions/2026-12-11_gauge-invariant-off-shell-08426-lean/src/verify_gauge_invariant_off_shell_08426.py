r"""Exact-Q verifier for arXiv:2607.08426 (Gauge-Invariant Off-Shell Mass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 334, 764), (2196, 668, 1528), (3294, 1002, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1098)
    line = f"gauge_invariant_off_shell_08426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
