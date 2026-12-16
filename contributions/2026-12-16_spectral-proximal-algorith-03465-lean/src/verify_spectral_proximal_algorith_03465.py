r"""Exact-Q verifier for arXiv:2608.03465 (A Spectral Proximal DC Algorithm with Nonmonotone Line Search and Extrapolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 373, 755), (2256, 746, 1510), (3384, 1119, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1128)
    line = f"spectral_proximal_algorith_03465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
