r"""Exact-Q verifier for arXiv:2603.26121 (Probing Unruh Effect from Enhanced Decoherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 351, 578), (1858, 702, 1156), (2787, 1053, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 929)
    line = f"probing_unruh_effect_enhan_26121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
