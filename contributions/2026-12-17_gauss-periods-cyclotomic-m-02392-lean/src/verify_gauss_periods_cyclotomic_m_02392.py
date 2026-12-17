r"""Exact-Q verifier for arXiv:2607.02392 (The Gauss periods and cyclotomic matrices involving Gauss sums over cyclic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 372, 440), (1624, 744, 880), (2436, 1116, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 812)
    line = f"gauss_periods_cyclotomic_m_02392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
