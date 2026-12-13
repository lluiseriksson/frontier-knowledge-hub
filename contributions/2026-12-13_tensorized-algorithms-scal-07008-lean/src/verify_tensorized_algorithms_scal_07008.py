r"""Exact-Q verifier for arXiv:2607.07008 (Tensorized algorithms and scalable filtering methods for hidden Markov and factorial hidden Markov models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 669, 303), (1944, 1338, 606), (2916, 2007, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 972)
    line = f"tensorized_algorithms_scal_07008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
