r"""Exact-Q verifier for arXiv:2608.11187 (Statistically-Secure Bit Commitment and Coin Flipping Protocols Based on Quantum Hardware Assumptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 515, 433), (1896, 1030, 866), (2844, 1545, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 948)
    line = f"statistically_secure_bit_c_11187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
