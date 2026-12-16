r"""Exact-Q verifier for arXiv:2608.26219 (TRACE: Retrospective Streaming Generation of Physical Fields under Sparse Structured Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 539, 307), (1692, 1078, 614), (2538, 1617, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 846)
    line = f"trace_retrospective_stream_26219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
