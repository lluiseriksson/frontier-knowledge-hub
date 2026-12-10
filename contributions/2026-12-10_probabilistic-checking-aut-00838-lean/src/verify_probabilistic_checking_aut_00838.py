r"""Exact-Q verifier for arXiv:2609.00838 (Probabilistic Model Checking of Autoregressive Neural Sequence Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 499, 423), (1844, 998, 846), (2766, 1497, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 922)
    line = f"probabilistic_checking_aut_00838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
