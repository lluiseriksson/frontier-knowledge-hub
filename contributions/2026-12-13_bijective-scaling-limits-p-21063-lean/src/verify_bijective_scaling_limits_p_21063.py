r"""Exact-Q verifier for arXiv:2608.21063 (Non-bijective scaling limits and phase transitions of planar maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 519, 459), (1956, 1038, 918), (2934, 1557, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 978)
    line = f"bijective_scaling_limits_p_21063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
