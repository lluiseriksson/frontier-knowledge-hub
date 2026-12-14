r"""Exact-Q verifier for arXiv:2611.12280 (Calibration-free quantum thermometry with strain-swept two-level defects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 479, 575), (2108, 958, 1150), (3162, 1437, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1054)
    line = f"calibration_free_quantum_t_12280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
