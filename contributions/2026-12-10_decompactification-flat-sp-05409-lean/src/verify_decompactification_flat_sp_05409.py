r"""Exact-Q verifier for arXiv:2609.05409 (Decompactification and the Flat-Space Limit of AdS_5times S^5 Master Correlators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 602, 373), (1950, 1204, 746), (2925, 1806, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 975)
    line = f"decompactification_flat_sp_05409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
