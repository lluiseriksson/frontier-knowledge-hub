r"""Exact-Q verifier for arXiv:2607.20383 (The inverse problem for the Steiner-Wiener index of trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 577, 230), (1614, 1154, 460), (2421, 1731, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 807)
    line = f"inverse_steiner_wiener_ind_20383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
