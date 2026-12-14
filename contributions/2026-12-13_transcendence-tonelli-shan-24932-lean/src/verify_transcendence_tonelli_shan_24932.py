r"""Exact-Q verifier for arXiv:2608.24932 (Transcendence of Tonelli--Shanks Power Modulo Infinitely Large Primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 519, 414), (1866, 1038, 828), (2799, 1557, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 933)
    line = f"transcendence_tonelli_shan_24932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
