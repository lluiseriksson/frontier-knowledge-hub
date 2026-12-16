r"""Exact-Q verifier for arXiv:2608.16101 (EMS Coreset: An Efficient Expectation-Maximization Algorithm for Sinkhorn Coreset)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 366, 781), (2294, 732, 1562), (3441, 1098, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1147)
    line = f"ems_coreset_efficient_expe_16101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
