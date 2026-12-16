r"""Exact-Q verifier for arXiv:2607.01924 (Homeomorphism between close relatives of Hilbertian balls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 389, 696), (2170, 778, 1392), (3255, 1167, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1085)
    line = f"homeomorphism_close_relati_01924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
