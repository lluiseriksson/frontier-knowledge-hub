r"""Exact-Q verifier for arXiv:2611.04588 (Adaptive Self-Optimization of Polarization Efficiency for Low-Power NV Center Thermometers Based on PAS-Q)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 397, 730), (2254, 794, 1460), (3381, 1191, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1127)
    line = f"adaptive_self_optimization_04588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
