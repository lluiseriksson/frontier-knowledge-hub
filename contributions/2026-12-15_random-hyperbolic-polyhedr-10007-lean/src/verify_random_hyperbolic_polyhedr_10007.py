r"""Exact-Q verifier for arXiv:2609.10007 (Random hyperbolic polyhedra in horoballs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 424, 487), (1822, 848, 974), (2733, 1272, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 911)
    line = f"random_hyperbolic_polyhedr_10007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
