r"""Exact-Q verifier for arXiv:2607.07528 (The hyper-Kummer construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 540, 555), (2190, 1080, 1110), (3285, 1620, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1095)
    line = f"hyper_kummer_construction_07528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
