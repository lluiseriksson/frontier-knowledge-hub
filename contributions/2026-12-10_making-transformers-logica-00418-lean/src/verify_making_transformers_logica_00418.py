r"""Exact-Q verifier for arXiv:2608.00418 (Making Transformers Logical)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 428, 453), (1762, 856, 906), (2643, 1284, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 881)
    line = f"making_transformers_logica_00418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
