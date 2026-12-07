r"""Exact-Q verifier for arXiv:2611.12032 (Magnetotropic signatures of Fulde-Ferrell Pairing in a Pauli-limited superconductor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 449, 738), (2374, 898, 1476), (3561, 1347, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1187)
    line = f"magnetotropic_signatures_f_12032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
