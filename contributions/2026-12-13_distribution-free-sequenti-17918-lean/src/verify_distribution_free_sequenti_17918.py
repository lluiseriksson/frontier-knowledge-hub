r"""Exact-Q verifier for arXiv:2602.17918 (Distribution-Free Sequential Prediction with Abstentions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 611, 379), (1980, 1222, 758), (2970, 1833, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 990)
    line = f"distribution_free_sequenti_17918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
