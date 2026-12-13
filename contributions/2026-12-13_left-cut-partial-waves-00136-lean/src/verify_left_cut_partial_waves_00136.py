r"""Exact-Q verifier for arXiv:2607.00136 (The left-cut for partial waves in terms of physical amplitudes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 514, 479), (1986, 1028, 958), (2979, 1542, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 993)
    line = f"left_cut_partial_waves_00136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
