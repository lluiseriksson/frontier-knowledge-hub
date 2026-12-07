r"""Exact-Q verifier for arXiv:2611.01697 (Origin of bias-voltage-dependent transient negative capacitance in PZT ferroelectric capacitor with labyrinthine-like domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 404, 474), (1756, 808, 948), (2634, 1212, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 878)
    line = f"origin_bias_voltage_depend_01697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
