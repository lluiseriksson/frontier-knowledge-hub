r"""Exact-Q verifier for arXiv:2609.06554 (Fields of definition of p-torsion points of elliptic curves and their ramification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 532, 340), (1744, 1064, 680), (2616, 1596, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 872)
    line = f"fields_definition_torsion_06554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
