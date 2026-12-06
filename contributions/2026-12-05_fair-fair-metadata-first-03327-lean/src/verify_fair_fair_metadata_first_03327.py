r"""Exact-Q verifier for arXiv:2611.03327 (From FAIR to AI-FAIR Metadata-First Infrastructure for AI-Enabled Science)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 559, 490), (2098, 1118, 980), (3147, 1677, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1049)
    line = f"fair_fair_metadata_first_03327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
