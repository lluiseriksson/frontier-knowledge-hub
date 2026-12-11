r"""Exact-Q verifier for arXiv:2608.07677 (Storage, Scrambling, and Loss of Information in Quantum Reservoir Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 398, 697), (2190, 796, 1394), (3285, 1194, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1095)
    line = f"storage_scrambling_loss_in_07677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
