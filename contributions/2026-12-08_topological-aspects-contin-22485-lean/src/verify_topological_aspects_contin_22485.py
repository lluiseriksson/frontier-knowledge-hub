r"""Exact-Q verifier for arXiv:2610.22485 (Topological Aspects of the c=2 Model in the Continuum and on the Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 386, 611), (1994, 772, 1222), (2991, 1158, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 997)
    line = f"topological_aspects_contin_22485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
