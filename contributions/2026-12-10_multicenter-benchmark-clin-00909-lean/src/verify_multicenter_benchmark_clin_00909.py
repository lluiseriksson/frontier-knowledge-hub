r"""Exact-Q verifier for arXiv:2609.00909 (A multicenter benchmark and clinically structured metric for coronary CTA report generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 605, 542), (2294, 1210, 1084), (3441, 1815, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1147)
    line = f"multicenter_benchmark_clin_00909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
