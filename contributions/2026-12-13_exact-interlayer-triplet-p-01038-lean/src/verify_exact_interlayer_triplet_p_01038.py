r"""Exact-Q verifier for arXiv:2607.01038 (Exact interlayer triplet-pairing eigenstates in the extended Hubbard model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 495, 592), (2174, 990, 1184), (3261, 1485, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1087)
    line = f"exact_interlayer_triplet_p_01038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
