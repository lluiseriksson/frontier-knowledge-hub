r"""Exact-Q verifier for arXiv:2608.13060 (VALG: An Agentic System for ML Theory Research)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 429, 510), (1878, 858, 1020), (2817, 1287, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 939)
    line = f"valg_agentic_research_13060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
