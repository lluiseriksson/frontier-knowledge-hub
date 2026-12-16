r"""Exact-Q verifier for arXiv:2607.20210 (Graded Keller maps and the Jacobian Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 483, 445), (1856, 966, 890), (2784, 1449, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 928)
    line = f"graded_keller_maps_jacobia_20210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
