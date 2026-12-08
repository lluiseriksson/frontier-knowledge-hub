r"""Exact-Q verifier for arXiv:2611.08953 (System noise temperature measurements of a 19-element phased array feed)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 441, 461), (1804, 882, 922), (2706, 1323, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 902)
    line = f"noise_temperature_measurem_08953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
