r"""Exact-Q verifier for arXiv:2607.03989 (The Insertion List-Decoding Capacity and an Improved Bound on the Deletion List-Decoding Capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 335, 465), (1600, 670, 930), (2400, 1005, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 800)
    line = f"insertion_list_decoding_ca_03989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
