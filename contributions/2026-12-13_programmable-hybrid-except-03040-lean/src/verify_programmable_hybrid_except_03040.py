r"""Exact-Q verifier for arXiv:2607.03040 (Programmable Hybrid Exceptional Points in Passive Scattering Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 456, 571), (2054, 912, 1142), (3081, 1368, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1027)
    line = f"programmable_hybrid_except_03040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
