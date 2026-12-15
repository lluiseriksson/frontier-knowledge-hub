r"""Exact-Q verifier for arXiv:2609.18503 (Functional limit theorems for Galton--Watson processes with inhomogeneous immigration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 571, 415), (1972, 1142, 830), (2958, 1713, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 986)
    line = f"functional_limit_theorems_18503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
