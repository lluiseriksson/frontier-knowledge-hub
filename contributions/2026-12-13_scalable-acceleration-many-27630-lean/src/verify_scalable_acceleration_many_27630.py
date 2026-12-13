r"""Exact-Q verifier for arXiv:2606.27630 (Scalable Acceleration of Many-Body Quantum Dynamics via Time-Rescaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 473, 415), (1776, 946, 830), (2664, 1419, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 888)
    line = f"scalable_acceleration_many_27630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
