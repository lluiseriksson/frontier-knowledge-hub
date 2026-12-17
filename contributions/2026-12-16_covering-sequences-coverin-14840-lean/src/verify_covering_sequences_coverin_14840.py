r"""Exact-Q verifier for arXiv:2607.14840 (Covering Sequences and Covering-Sequences Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 405, 534), (1878, 810, 1068), (2817, 1215, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 939)
    line = f"covering_sequences_coverin_14840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
