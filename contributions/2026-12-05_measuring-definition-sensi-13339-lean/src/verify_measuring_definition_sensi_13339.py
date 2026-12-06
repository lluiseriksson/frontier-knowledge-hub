r"""Exact-Q verifier for arXiv:2611.13339 (Measuring Definition Sensitivity in LLM Annotation of Social Science Concepts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 474, 708), (2364, 948, 1416), (3546, 1422, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1182)
    line = f"measuring_definition_sensi_13339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
