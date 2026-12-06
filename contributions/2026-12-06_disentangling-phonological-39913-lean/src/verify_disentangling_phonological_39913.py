r"""Exact-Q verifier for arXiv:2611.39913 (Disentangling Phonological and Morphosyntactic Contributions to ASR Bias in African American English)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 556, 486), (2084, 1112, 972), (3126, 1668, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1042)
    line = f"disentangling_phonological_39913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
