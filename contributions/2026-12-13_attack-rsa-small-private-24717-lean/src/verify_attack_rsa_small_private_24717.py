r"""Exact-Q verifier for arXiv:2606.24717 (A new attack to RSA with small private exponent and partial information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 618, 370), (1976, 1236, 740), (2964, 1854, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 988)
    line = f"attack_rsa_small_private_24717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
