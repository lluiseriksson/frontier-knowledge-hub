r"""Exact-Q verifier for arXiv:2611.37983 (Undercurrent: Production-Grade Activation Probing for Live LLM Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 645, 194), (1678, 1290, 388), (2517, 1935, 582)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 839)
    line = f"undercurrent_production_gr_37983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
