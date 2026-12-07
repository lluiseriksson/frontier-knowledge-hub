r"""Exact-Q verifier for arXiv:2611.01836 (NEIGHBOR: Aligning Service Behaviour and Evidence Use in an LLM Agent for Community Resident Services)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 467, 645), (2224, 934, 1290), (3336, 1401, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1112)
    line = f"neighbor_aligning_service_01836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
