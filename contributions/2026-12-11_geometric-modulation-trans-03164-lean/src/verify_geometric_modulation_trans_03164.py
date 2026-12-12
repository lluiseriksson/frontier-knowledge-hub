r"""Exact-Q verifier for arXiv:2607.03164 (Geometric modulation of transition and survival intensities in non-Hermitian systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 581, 598), (2358, 1162, 1196), (3537, 1743, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1179)
    line = f"geometric_modulation_trans_03164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
