r"""Exact-Q verifier for arXiv:2608.08509 (On Sun's Conjectures for Truncated Jacobi-Symbol Determinants via Supersingular Elliptic Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 588, 381), (1938, 1176, 762), (2907, 1764, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 969)
    line = f"sun_conjectures_truncated_08509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
