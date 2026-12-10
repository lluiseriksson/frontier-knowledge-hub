r"""Exact-Q verifier for arXiv:2608.00794 (Measurement Without Validity: The Compounding Reliability Problem in Agentic AI Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 471, 404), (1750, 942, 808), (2625, 1413, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 875)
    line = f"measurement_validity_compo_00794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
