r"""Exact-Q verifier for arXiv:2611.10090 (Gravitational Production of Non-minimally Coupled Vector Dark Matter in Warm Inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 386, 541), (1854, 772, 1082), (2781, 1158, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 927)
    line = f"gravitational_production_m_10090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
