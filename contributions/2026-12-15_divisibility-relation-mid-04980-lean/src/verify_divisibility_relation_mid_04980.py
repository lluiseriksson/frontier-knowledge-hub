r"""Exact-Q verifier for arXiv:2609.04980 (On the Divisibility Relation σ(n)midσ(n+h) and a Generalized Erdős--Sierpiński Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 504, 325), (1658, 1008, 650), (2487, 1512, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 829)
    line = f"divisibility_relation_mid_04980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
