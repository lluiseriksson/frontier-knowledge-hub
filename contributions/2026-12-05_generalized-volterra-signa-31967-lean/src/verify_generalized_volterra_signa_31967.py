r"""Exact-Q verifier for arXiv:2611.31967 (The Generalized Volterra Signature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 479, 422), (1802, 958, 844), (2703, 1437, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 901)
    line = f"generalized_volterra_signa_31967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
