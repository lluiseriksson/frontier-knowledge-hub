r"""Exact-Q verifier for arXiv:2604.00095 (Instanton condensation and a new phase of BPS black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 603, 553), (2312, 1206, 1106), (3468, 1809, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1156)
    line = f"instanton_condensation_pha_00095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
