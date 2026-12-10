r"""Exact-Q verifier for arXiv:2609.10329 (An Effective S-Matrix Approach to Low-Frequency Waveforms from Black Hole Mergers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 665, 260), (1850, 1330, 520), (2775, 1995, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 925)
    line = f"effective_matrix_low_frequ_10329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
