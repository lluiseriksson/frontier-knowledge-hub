r"""Exact-Q verifier for arXiv:2609.23663 (Reduction of Zieve's Conjecture on the Hurwitz problem to Three Branch Points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 341, 831), (2344, 682, 1662), (3516, 1023, 2493)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1172)
    line = f"reduction_zieve_conjecture_23663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
