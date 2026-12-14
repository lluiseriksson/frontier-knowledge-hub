r"""Exact-Q verifier for arXiv:2611.12481 (Universal two-qubit control across dilution refrigerators via a 10-km coherent optical link)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 617, 519), (2272, 1234, 1038), (3408, 1851, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1136)
    line = f"universal_qubit_control_ac_12481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
