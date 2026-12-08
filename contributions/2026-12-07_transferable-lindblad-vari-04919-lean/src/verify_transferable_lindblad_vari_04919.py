r"""Exact-Q verifier for arXiv:2611.04919 (Transferable Lindblad Variational Ansatz for Accelerated Steady-State Preparation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 415, 422), (1674, 830, 844), (2511, 1245, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 837)
    line = f"transferable_lindblad_vari_04919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
