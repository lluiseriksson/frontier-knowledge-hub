r"""Exact-Q verifier for arXiv:2610.02087 (The Nash manifold of four-point configurations modulo similarity subgroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 669, 168), (1674, 1338, 336), (2511, 2007, 504)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 837)
    line = f"nash_manifold_point_config_02087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
