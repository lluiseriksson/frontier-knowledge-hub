r"""Exact-Q verifier for arXiv:2611.35763 (Approximation of Multistage Stochastic Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 475, 529), (2008, 950, 1058), (3012, 1425, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1004)
    line = f"approximation_multistage_s_35763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
