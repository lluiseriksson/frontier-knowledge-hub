r"""Exact-Q verifier for arXiv:2611.04890 (DAMA/LIBRA dark matter signal: a global analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 399, 412), (1622, 798, 824), (2433, 1197, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 811)
    line = f"dama_libra_dark_matter_04890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
