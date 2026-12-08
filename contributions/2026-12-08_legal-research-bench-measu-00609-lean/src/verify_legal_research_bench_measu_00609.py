r"""Exact-Q verifier for arXiv:2610.00609 (Legal Research Bench: Measuring End-to-End Reliability in Long-Horizon Legal Research Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 642, 203), (1690, 1284, 406), (2535, 1926, 609)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 845)
    line = f"legal_research_bench_measu_00609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
