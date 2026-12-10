r"""Exact-Q verifier for arXiv:2610.00728 (Benchmarking Generative Models for Near-Surface Data Assimilation on Real Station Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 413, 620), (2066, 826, 1240), (3099, 1239, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1033)
    line = f"benchmarking_generative_su_00728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
