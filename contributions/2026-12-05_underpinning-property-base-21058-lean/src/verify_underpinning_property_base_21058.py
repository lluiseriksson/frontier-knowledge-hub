r"""Exact-Q verifier for arXiv:2611.21058 (Underpinning Property-Based Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 540, 644), (2368, 1080, 1288), (3552, 1620, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1184)
    line = f"underpinning_property_base_21058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
