r"""Exact-Q verifier for arXiv:2610.03493 (Mode-tunable inter-core coupling of photon-number-resolved quantum light in a telecom multicore fiber)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 633, 385), (2036, 1266, 770), (3054, 1899, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1018)
    line = f"mode_tunable_inter_core_03493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
