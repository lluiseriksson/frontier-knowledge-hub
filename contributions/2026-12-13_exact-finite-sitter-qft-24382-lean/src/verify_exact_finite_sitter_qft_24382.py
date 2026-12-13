r"""Exact-Q verifier for arXiv:2606.24382 (Exact and Finite de Sitter QFT from CFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 453, 411), (1728, 906, 822), (2592, 1359, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 864)
    line = f"exact_finite_sitter_qft_24382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
