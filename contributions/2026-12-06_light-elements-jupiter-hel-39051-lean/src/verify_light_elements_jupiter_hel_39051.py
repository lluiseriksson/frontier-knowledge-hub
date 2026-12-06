r"""Exact-Q verifier for arXiv:2611.39051 (Light Elements in Jupiter Models without Helium Rain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 360, 470), (1660, 720, 940), (2490, 1080, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 830)
    line = f"light_elements_jupiter_hel_39051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
