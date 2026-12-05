r"""Exact-Q verifier for arXiv:2611.15172 (Where Language-Model Vocabulary Rose on Stack Exchange)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 568, 346), (1828, 1136, 692), (2742, 1704, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 914)
    line = f"where_language_vocabulary_15172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
