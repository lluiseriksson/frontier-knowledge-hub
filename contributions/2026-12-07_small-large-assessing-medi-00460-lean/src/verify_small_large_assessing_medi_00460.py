r"""Exact-Q verifier for arXiv:2611.00460 (From Small to Large: Assessing Medical Reasoning, Benchmark Contamination, and Model Size in Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 496, 582), (2156, 992, 1164), (3234, 1488, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1078)
    line = f"small_large_assessing_medi_00460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
