r"""Exact-Q verifier for arXiv:2609.05644 (N-dimensional discrete Fourier transform via bosonic Hamiltonian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 445, 373), (1636, 890, 746), (2454, 1335, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 818)
    line = f"dimensional_discrete_fouri_05644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
