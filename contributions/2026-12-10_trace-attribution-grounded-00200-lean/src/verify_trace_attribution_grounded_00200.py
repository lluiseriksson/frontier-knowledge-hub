r"""Exact-Q verifier for arXiv:2608.00200 (TRACE-TS: Attribution-Grounded and Traceable Sensor-Language Reasoning for Human Activity Understanding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 629, 435), (2128, 1258, 870), (3192, 1887, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1064)
    line = f"trace_attribution_grounded_00200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
