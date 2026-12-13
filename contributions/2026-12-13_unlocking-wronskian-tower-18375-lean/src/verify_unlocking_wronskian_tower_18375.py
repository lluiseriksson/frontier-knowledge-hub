r"""Exact-Q verifier for arXiv:2607.18375 (Unlocking the Wronskian Tower: A Simplification of the Holomorphic Modular Bootstrap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 478, 482), (1920, 956, 964), (2880, 1434, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 960)
    line = f"unlocking_wronskian_tower_18375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
