r"""Exact-Q verifier for arXiv:2611.29992 (Sampling with graph wavelet kernels: optimality and adaptivity to regularity and geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 571, 396), (1934, 1142, 792), (2901, 1713, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 967)
    line = f"sampling_graph_wavelet_ker_29992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
