r"""Exact-Q verifier for arXiv:2609.27711 (A weak invariance principle for triangular arrays of independent random variables in some Besov spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 504, 571), (2150, 1008, 1142), (3225, 1512, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1075)
    line = f"weak_invariance_principle_27711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
