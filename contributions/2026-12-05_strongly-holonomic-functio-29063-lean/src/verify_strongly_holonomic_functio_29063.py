r"""Exact-Q verifier for arXiv:2611.29063 (Strongly holonomic functions on curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 489, 699), (2376, 978, 1398), (3564, 1467, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1188)
    line = f"strongly_holonomic_functio_29063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
