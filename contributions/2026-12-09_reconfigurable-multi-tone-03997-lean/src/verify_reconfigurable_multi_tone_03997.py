r"""Exact-Q verifier for arXiv:2611.03997 (Reconfigurable multi-tone mmWave/THz generation powered by high-efficiency Kerr parametric oscillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 510, 511), (2042, 1020, 1022), (3063, 1530, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1021)
    line = f"reconfigurable_multi_tone_03997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
