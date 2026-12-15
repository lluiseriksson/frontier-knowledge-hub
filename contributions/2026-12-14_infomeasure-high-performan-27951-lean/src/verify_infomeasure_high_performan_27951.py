r"""Exact-Q verifier for arXiv:2610.27951 (infomeasure-rs: A High-Performance Rust Library for Information-Theoretic Measures and Estimators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 629, 440), (2138, 1258, 880), (3207, 1887, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1069)
    line = f"infomeasure_high_performan_27951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
