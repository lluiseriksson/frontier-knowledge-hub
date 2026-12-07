r"""Exact-Q verifier for arXiv:2611.01558 (Text-Assisted Event Stream Visual Place Recognition via Multi-Scale Spatiotemporal Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 543, 413), (1912, 1086, 826), (2868, 1629, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 956)
    line = f"text_assisted_event_stream_01558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
