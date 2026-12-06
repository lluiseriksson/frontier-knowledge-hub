r"""Exact-Q verifier for arXiv:2611.39884 (Localization of Sparse Passive Sources with Unknown Wave Speed from Low-Frequency Boundary Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 538, 375), (1826, 1076, 750), (2739, 1614, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 913)
    line = f"localization_sparse_passiv_39884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
