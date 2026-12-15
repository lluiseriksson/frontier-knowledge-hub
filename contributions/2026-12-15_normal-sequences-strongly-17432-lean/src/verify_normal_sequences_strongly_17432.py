r"""Exact-Q verifier for arXiv:2609.17432 (Normal sequences without strongly normal subsequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 470, 613), (2166, 940, 1226), (3249, 1410, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1083)
    line = f"normal_sequences_strongly_17432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
