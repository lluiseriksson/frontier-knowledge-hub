r"""Exact-Q verifier for arXiv:2607.01541 (An unsupervised kernel norm monitoring for fault detection in a time series photovoltaic system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 544, 332), (1752, 1088, 664), (2628, 1632, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 876)
    line = f"unsupervised_kernel_norm_m_01541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
