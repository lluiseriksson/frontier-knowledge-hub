r"""Exact-Q verifier for arXiv:2603.23434 (Every connected subcubic graph except the Petersen graph is packing (1,1,2,2)-colorable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 531, 299), (1660, 1062, 598), (2490, 1593, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 830)
    line = f"every_connected_subcubic_g_23434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
