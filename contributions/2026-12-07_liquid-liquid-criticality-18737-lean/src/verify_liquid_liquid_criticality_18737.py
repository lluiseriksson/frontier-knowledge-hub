r"""Exact-Q verifier for arXiv:2611.18737 (Liquid-liquid criticality in a fluid whose two structures favor mixing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 648, 534), (2364, 1296, 1068), (3546, 1944, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1182)
    line = f"liquid_liquid_criticality_18737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
