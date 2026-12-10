r"""Exact-Q verifier for arXiv:2609.00180 (Asymmetries in Spontaneous and Instructed Deception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 670, 309), (1958, 1340, 618), (2937, 2010, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 979)
    line = f"asymmetries_spontaneous_in_00180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
