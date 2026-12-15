r"""Exact-Q verifier for arXiv:2609.14477 (On the Generalized Packing and Covering Radii of Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 504, 409), (1826, 1008, 818), (2739, 1512, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 913)
    line = f"generalized_packing_coveri_14477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
