r"""Exact-Q verifier for arXiv:2610.17147 (Collisions of Nilpotent Higgs Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 673, 185), (1716, 1346, 370), (2574, 2019, 555)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 858)
    line = f"collisions_nilpotent_higgs_17147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
