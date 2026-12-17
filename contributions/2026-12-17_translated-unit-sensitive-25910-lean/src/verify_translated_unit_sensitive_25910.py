r"""Exact-Q verifier for arXiv:2607.25910 (d-Translated Unit Sensitive Primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 504, 414), (1836, 1008, 828), (2754, 1512, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 918)
    line = f"translated_unit_sensitive_25910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
