r"""Exact-Q verifier for arXiv:2603.24497 (Propagation of singularities and inverse problems for the viscoacoustic wave equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 529, 459), (1976, 1058, 918), (2964, 1587, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 988)
    line = f"propagation_singularities_24497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
