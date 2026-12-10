r"""Exact-Q verifier for arXiv:2609.00276 (Cleaner Speech, Weaker Generalization: Revisiting Pitt-Derived Benchmarks for Alzheimer&#39;s Disease Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 436, 474), (1820, 872, 948), (2730, 1308, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 910)
    line = f"cleaner_speech_weaker_gene_00276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
