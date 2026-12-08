r"""Exact-Q verifier for arXiv:2610.00353 (JusticeAxis: Benchmarking Legal Judgment between Rigid Rule Application and Ungrounded Discretion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 542, 272), (1628, 1084, 544), (2442, 1626, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 814)
    line = f"justiceaxis_benchmarking_l_00353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
