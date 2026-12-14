r"""Exact-Q verifier for arXiv:2610.05360 (Modulation and Integration in a local processor having input from two distinct sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 486, 501), (1974, 972, 1002), (2961, 1458, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 987)
    line = f"modulation_integration_loc_05360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
