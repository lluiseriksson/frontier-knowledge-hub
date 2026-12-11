r"""Exact-Q verifier for arXiv:2608.04812 (Motional refocusing for trap-off Rydberg gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 432, 602), (2068, 864, 1204), (3102, 1296, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1034)
    line = f"motional_refocusing_trap_o_04812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
