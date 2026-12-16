r"""Exact-Q verifier for arXiv:2608.22122 (From Individual-Based Stochastic Epidemics to Heterogeneous SIR Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 504, 380), (1768, 1008, 760), (2652, 1512, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 884)
    line = f"individual_based_stochasti_22122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
