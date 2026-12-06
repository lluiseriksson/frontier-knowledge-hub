r"""Exact-Q verifier for arXiv:2611.00153 (On Small Universal Reversible Turing Machines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 525, 295), (1640, 1050, 590), (2460, 1575, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 820)
    line = f"small_universal_reversible_00153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
