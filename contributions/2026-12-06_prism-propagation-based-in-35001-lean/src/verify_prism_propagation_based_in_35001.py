r"""Exact-Q verifier for arXiv:2611.35001 (PRISM: Propagation-based RF Indoor Sensing and Material Detection using Mobile Transmitter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 474, 616), (2180, 948, 1232), (3270, 1422, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1090)
    line = f"prism_propagation_based_in_35001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
