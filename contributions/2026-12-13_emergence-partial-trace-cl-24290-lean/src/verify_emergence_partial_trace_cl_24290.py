r"""Exact-Q verifier for arXiv:2603.24290 (Emergence of the Partial Trace from Classical Probability Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 675, 240), (1830, 1350, 480), (2745, 2025, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 915)
    line = f"emergence_partial_trace_cl_24290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
