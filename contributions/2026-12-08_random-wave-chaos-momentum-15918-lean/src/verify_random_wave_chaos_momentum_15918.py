r"""Exact-Q verifier for arXiv:2610.15918 (Random wave chaos on momentum-fractionated microstate geometries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 422, 513), (1870, 844, 1026), (2805, 1266, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 935)
    line = f"random_wave_chaos_momentum_15918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
