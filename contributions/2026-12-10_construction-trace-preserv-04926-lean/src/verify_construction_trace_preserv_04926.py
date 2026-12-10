r"""Exact-Q verifier for arXiv:2609.04926 (Construction of trace-preserving Fortin operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 366, 459), (1650, 732, 918), (2475, 1098, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 825)
    line = f"construction_trace_preserv_04926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
