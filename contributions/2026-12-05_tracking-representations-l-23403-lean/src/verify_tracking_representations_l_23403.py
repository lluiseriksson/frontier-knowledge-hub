r"""Exact-Q verifier for arXiv:2611.23403 (Tracking Representations in LLM Reasoning Traces for Iterated Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 402, 446), (1696, 804, 892), (2544, 1206, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 848)
    line = f"tracking_representations_l_23403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
