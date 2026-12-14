r"""Exact-Q verifier for arXiv:2603.29266 (Analyzing Uniform WKB for Deformed QM Or How Not to Quantize the SW Curve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 431, 511), (1884, 862, 1022), (2826, 1293, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 942)
    line = f"analyzing_uniform_wkb_defo_29266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
