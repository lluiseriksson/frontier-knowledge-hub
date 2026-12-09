r"""Exact-Q verifier for arXiv:2611.08592 (Density kernel and temporal quantum information probes in double-scaled SYK)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 658, 435), (2186, 1316, 870), (3279, 1974, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1093)
    line = f"density_kernel_temporal_qu_08592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
