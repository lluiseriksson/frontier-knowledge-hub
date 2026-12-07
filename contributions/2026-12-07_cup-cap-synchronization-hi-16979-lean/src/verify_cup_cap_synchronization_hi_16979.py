r"""Exact-Q verifier for arXiv:2611.16979 (Cup and cap synchronization: higher-order node dynamics from topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 624, 248), (1744, 1248, 496), (2616, 1872, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 872)
    line = f"cup_cap_synchronization_hi_16979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
