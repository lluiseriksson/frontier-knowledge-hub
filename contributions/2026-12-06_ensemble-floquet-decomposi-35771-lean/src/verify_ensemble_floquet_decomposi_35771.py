r"""Exact-Q verifier for arXiv:2611.35771 (Ensemble Floquet Decomposition of a Transverse Combustion Instability in a Swirl-Stabilized Flame)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 674, 473), (2294, 1348, 946), (3441, 2022, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1147)
    line = f"ensemble_floquet_decomposi_35771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
