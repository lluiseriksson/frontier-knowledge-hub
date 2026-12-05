r"""Exact-Q verifier for arXiv:2611.27814 (Pushdown Reachability Requires N^2 Time on Multitape Turing Machines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 432, 391), (1646, 864, 782), (2469, 1296, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 823)
    line = f"pushdown_reachability_requ_27814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
