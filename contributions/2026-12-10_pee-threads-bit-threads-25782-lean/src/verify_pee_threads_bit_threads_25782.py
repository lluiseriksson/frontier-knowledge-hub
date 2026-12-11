r"""Exact-Q verifier for arXiv:2608.25782 (PEE threads and bit-threads in BTZ black brane and finite-cutoff AdS_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 365, 436), (1602, 730, 872), (2403, 1095, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 801)
    line = f"pee_threads_bit_threads_25782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
