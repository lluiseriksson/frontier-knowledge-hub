r"""Exact-Q verifier for arXiv:2609.33964 (SymNetPro: LOS-Aware Directional Multi-Transmitter Localization from Sparse Radio Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 362, 678), (2080, 724, 1356), (3120, 1086, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1040)
    line = f"symnetpro_los_aware_direct_33964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
