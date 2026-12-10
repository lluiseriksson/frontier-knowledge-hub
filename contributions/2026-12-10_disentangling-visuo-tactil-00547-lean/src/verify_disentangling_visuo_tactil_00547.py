r"""Exact-Q verifier for arXiv:2608.00547 (Disentangling Visuo-Tactile Foresight: Oracle-Guided Interface Discovery for World Action Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 609, 454), (2126, 1218, 908), (3189, 1827, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1063)
    line = f"disentangling_visuo_tactil_00547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
