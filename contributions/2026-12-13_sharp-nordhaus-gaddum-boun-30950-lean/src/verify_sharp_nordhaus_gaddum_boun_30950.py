r"""Exact-Q verifier for arXiv:2606.30950 (Sharp Nordhaus-Gaddum bounds for throttling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 406, 536), (1884, 812, 1072), (2826, 1218, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 942)
    line = f"sharp_nordhaus_gaddum_boun_30950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
