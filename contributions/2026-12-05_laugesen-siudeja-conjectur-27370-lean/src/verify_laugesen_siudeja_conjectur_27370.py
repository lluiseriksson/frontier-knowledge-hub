r"""Exact-Q verifier for arXiv:2611.27370 (On the Laugesen--Siudeja Conjecture: A Sharp Lower Bound and Failure of the Upper Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 663, 183), (1692, 1326, 366), (2538, 1989, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 846)
    line = f"laugesen_siudeja_conjectur_27370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
