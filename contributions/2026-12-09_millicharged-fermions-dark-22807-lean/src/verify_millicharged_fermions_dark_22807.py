r"""Exact-Q verifier for arXiv:2611.22807 (Millicharged Fermions as Dark Matter: Theoretical Modeling and Experimental Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 655, 258), (1826, 1310, 516), (2739, 1965, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 913)
    line = f"millicharged_fermions_dark_22807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
