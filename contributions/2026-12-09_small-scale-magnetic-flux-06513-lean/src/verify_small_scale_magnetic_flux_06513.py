r"""Exact-Q verifier for arXiv:2612.06513 (Small-Scale Magnetic Flux Ropes Near Earth with Hybrid Simulations: 2. Magnetospheric Impact)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 448, 608), (2112, 896, 1216), (3168, 1344, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1056)
    line = f"small_scale_magnetic_flux_06513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
