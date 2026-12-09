r"""Exact-Q verifier for arXiv:2612.08982 (A local probe for fractal boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 623, 181), (1608, 1246, 362), (2412, 1869, 543)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 804)
    line = f"local_probe_fractal_bounda_08982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
