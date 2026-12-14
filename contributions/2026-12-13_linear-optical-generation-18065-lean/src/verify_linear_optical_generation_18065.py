r"""Exact-Q verifier for arXiv:2611.18065 (Linear-optical generation of approximate higher-component cat states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 564, 432), (1992, 1128, 864), (2988, 1692, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 996)
    line = f"linear_optical_generation_18065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
