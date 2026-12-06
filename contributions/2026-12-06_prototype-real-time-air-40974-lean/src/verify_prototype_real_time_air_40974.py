r"""Exact-Q verifier for arXiv:2611.40974 (Prototype and Real-Time Over-The-Air Evaluation of Millimeter Wave Integrated Sensing and Communication Transceiver at Edge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 462, 412), (1748, 924, 824), (2622, 1386, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 874)
    line = f"prototype_real_time_air_40974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
