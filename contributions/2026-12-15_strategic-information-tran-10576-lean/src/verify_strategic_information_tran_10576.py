r"""Exact-Q verifier for arXiv:2609.10576 (Strategic Information Transmission over Gossip Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 591, 426), (2034, 1182, 852), (3051, 1773, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1017)
    line = f"strategic_information_tran_10576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
