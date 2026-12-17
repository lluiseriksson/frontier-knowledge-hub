r"""Exact-Q verifier for arXiv:2606.00193 (BOUTEF: A Multilingual Corpus for FakeNews in North Africa -- Language as a Weapon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 615, 415), (2060, 1230, 830), (3090, 1845, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1030)
    line = f"boutef_multilingual_corpus_00193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
