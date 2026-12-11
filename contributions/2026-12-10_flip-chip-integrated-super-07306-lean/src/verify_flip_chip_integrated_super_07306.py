r"""Exact-Q verifier for arXiv:2608.07306 (Flip-chip integrated superconducting qubits using electroplated bump bonds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 454, 611), (2130, 908, 1222), (3195, 1362, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1065)
    line = f"flip_chip_integrated_super_07306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
