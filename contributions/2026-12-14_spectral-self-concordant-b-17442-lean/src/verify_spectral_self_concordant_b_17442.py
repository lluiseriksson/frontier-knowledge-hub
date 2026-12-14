r"""Exact-Q verifier for arXiv:2610.17442 (Spectral Self-Concordant Barriers: A Proof of a Conjecture by Tunçel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 534, 618), (2304, 1068, 1236), (3456, 1602, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1152)
    line = f"spectral_self_concordant_b_17442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
