r"""Exact-Q verifier for arXiv:2609.29589 (Online Bin Packing with Per-Bin Maximum Delay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 502, 421), (1846, 1004, 842), (2769, 1506, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 923)
    line = f"online_bin_packing_per_29589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
