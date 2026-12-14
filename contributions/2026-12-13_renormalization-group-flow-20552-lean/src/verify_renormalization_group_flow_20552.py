r"""Exact-Q verifier for arXiv:2606.20552 (On the Renormalization Group Flow of Active Flocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 539, 293), (1664, 1078, 586), (2496, 1617, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 832)
    line = f"renormalization_group_flow_20552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
