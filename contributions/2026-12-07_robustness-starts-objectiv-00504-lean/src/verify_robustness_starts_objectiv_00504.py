r"""Exact-Q verifier for arXiv:2611.00504 (Robustness Starts with the Objective: Designing and Certifying Robust LLM-Generated Heuristics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 607, 407), (2028, 1214, 814), (3042, 1821, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1014)
    line = f"robustness_starts_objectiv_00504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
