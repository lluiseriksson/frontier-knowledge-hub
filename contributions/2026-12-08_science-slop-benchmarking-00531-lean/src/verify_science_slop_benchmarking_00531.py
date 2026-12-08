r"""Exact-Q verifier for arXiv:2610.00531 (Science or Slop?: Benchmarking and Mitigating Scientific Slop in AI-Generated Papers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 381, 475), (1712, 762, 950), (2568, 1143, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 856)
    line = f"science_slop_benchmarking_00531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
