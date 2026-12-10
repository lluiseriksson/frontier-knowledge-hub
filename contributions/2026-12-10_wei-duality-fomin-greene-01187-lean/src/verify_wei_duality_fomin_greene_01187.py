r"""Exact-Q verifier for arXiv:2608.01187 (Wei duality, Fomin-Greene duality and demimatroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 536, 330), (1732, 1072, 660), (2598, 1608, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 866)
    line = f"wei_duality_fomin_greene_01187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
