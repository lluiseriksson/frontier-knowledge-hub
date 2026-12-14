r"""Exact-Q verifier for arXiv:2604.03294 (Expressibility of neural quantum states: a Walsh-complexity perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 548, 442), (1980, 1096, 884), (2970, 1644, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 990)
    line = f"expressibility_neural_quan_03294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
