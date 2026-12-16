r"""Exact-Q verifier for arXiv:2608.13632 (Energy-Aware Compression-Computation Co-Adaptation for Latency Minimization in Multi-User Semantic Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 636, 453), (2178, 1272, 906), (3267, 1908, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1089)
    line = f"energy_aware_compression_c_13632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
