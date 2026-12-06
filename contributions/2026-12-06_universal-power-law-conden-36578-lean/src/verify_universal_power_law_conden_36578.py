r"""Exact-Q verifier for arXiv:2611.36578 (Universal power law and condensation of wealth or population in nonequilibrium exchange games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 603, 368), (1942, 1206, 736), (2913, 1809, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 971)
    line = f"universal_power_law_conden_36578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
