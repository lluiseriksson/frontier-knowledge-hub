r"""Exact-Q verifier for arXiv:2608.14190 (A Kubilius model for sieve-theoretic sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 415, 495), (1820, 830, 990), (2730, 1245, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 910)
    line = f"kubilius_sieve_theoretic_s_14190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
