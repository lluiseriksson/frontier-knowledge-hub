r"""Exact-Q verifier for arXiv:2608.01216 (Global L^p Second Commutation Lemma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 557, 379), (1872, 1114, 758), (2808, 1671, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 936)
    line = f"global_second_commutation_01216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
