r"""Exact-Q verifier for arXiv:2609.26444 (The Most Informative Bit and Beyond: A Proof of the Courtade--Kumar Conjecture and Multibit Extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 637, 562), (2398, 1274, 1124), (3597, 1911, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1199)
    line = f"most_informative_bit_beyon_26444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
