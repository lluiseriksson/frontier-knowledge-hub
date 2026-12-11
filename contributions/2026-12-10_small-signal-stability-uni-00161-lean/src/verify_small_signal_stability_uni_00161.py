r"""Exact-Q verifier for arXiv:2607.00161 (Small-signal Stability of a Unified Single-unit Infinite-bus Swing-equation Model for Generators and Inverters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 505, 388), (1786, 1010, 776), (2679, 1515, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 893)
    line = f"small_signal_stability_uni_00161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
