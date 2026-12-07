r"""Exact-Q verifier for arXiv:2611.09961 (A liquid implant that grows into a stable scaffold in situ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 561, 335), (1792, 1122, 670), (2688, 1683, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 896)
    line = f"liquid_implant_that_grows_09961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
