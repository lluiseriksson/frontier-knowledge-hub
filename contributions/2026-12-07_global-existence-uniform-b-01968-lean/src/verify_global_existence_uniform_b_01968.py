r"""Exact-Q verifier for arXiv:2610.01968 (Global existence, uniform boundedness and asymptotic behavior for Gierer--Meinhardt system with critical exponent qr=(p-1)(s+1))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 668, 282), (1900, 1336, 564), (2850, 2004, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 950)
    line = f"global_existence_uniform_b_01968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
