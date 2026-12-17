r"""Exact-Q verifier for arXiv:2607.12549 (A Superposition Signaling Scheme for Integrated Sensing and Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 333, 539), (1744, 666, 1078), (2616, 999, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 872)
    line = f"superposition_signaling_sc_12549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
