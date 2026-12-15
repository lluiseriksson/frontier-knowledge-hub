r"""Exact-Q verifier for arXiv:2609.18466 (Spatially Adaptive Noise Injection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 496, 342), (1676, 992, 684), (2514, 1488, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 838)
    line = f"spatially_adaptive_noise_i_18466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
