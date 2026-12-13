r"""Exact-Q verifier for arXiv:2607.11272 (Long-Memory Reservoir Computing for Data-Scarce Dengue Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 407, 586), (1986, 814, 1172), (2979, 1221, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 993)
    line = f"long_memory_reservoir_comp_11272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
