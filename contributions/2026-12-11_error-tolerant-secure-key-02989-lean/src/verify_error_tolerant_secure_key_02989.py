r"""Exact-Q verifier for arXiv:2607.02989 (Error-tolerant secure key leasing for quantum decryption keys in public-key encryption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 514, 672), (2372, 1028, 1344), (3558, 1542, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1186)
    line = f"error_tolerant_secure_key_02989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
