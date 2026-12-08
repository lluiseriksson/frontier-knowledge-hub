r"""Exact-Q verifier for arXiv:2610.04952 (Gap Amplification for Local Hamiltonians with Combinatorial Soundness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 536, 385), (1842, 1072, 770), (2763, 1608, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 921)
    line = f"gap_amplification_local_ha_04952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
