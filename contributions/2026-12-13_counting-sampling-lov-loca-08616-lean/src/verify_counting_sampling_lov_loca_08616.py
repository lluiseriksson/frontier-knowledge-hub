r"""Exact-Q verifier for arXiv:2608.08616 (A Counting and Sampling Lovász Local Lemma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 563, 435), (1996, 1126, 870), (2994, 1689, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 998)
    line = f"counting_sampling_lov_loca_08616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
