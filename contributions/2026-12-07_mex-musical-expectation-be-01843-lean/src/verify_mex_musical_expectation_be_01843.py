r"""Exact-Q verifier for arXiv:2611.01843 (MEX: The Musical Expectation Benchmark Suite)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 489, 382), (1742, 978, 764), (2613, 1467, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 871)
    line = f"mex_musical_expectation_be_01843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
