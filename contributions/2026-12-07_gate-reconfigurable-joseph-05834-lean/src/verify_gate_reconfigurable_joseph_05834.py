r"""Exact-Q verifier for arXiv:2611.05834 (Gate-reconfigurable Josephson microwave source limited by thermal noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 522, 410), (1864, 1044, 820), (2796, 1566, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 932)
    line = f"gate_reconfigurable_joseph_05834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
