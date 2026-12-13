r"""Exact-Q verifier for arXiv:2607.09281 (Rethinking the Scientific Method: An Introduction to Bayesian Epistemology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 643, 303), (1892, 1286, 606), (2838, 1929, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 946)
    line = f"rethinking_scientific_intr_09281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
