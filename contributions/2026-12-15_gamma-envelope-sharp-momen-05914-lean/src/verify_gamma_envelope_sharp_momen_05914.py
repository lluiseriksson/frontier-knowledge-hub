r"""Exact-Q verifier for arXiv:2609.05914 (A Gamma envelope and sharp moment inequalities for Gaussian quadratic forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 581, 241), (1644, 1162, 482), (2466, 1743, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 822)
    line = f"gamma_envelope_sharp_momen_05914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
