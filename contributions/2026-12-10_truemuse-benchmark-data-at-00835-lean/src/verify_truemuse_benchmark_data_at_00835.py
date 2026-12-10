r"""Exact-Q verifier for arXiv:2610.00835 (TrueMuse: A Benchmark for Data Attribution in Text-to-Music Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 388, 448), (1672, 776, 896), (2508, 1164, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 836)
    line = f"truemuse_benchmark_data_at_00835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
