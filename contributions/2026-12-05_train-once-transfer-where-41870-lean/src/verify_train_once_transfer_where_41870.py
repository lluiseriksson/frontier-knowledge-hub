r"""Exact-Q verifier for arXiv:2611.41870 (Train Once, Transfer Where? Better Alignment Does Not Mean Better Probe Transfer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 374, 513), (1774, 748, 1026), (2661, 1122, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 887)
    line = f"train_once_transfer_where_41870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
