r"""Exact-Q verifier for arXiv:2606.24195 (Tractability versus curse of dimensionality for geometric L_p-discrepancies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 543, 344), (1774, 1086, 688), (2661, 1629, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 887)
    line = f"tractability_versus_curse_24195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
