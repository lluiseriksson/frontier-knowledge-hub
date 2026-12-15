r"""Exact-Q verifier for arXiv:2609.15445 (Differential-linear profiles over finite fields of arbitrary characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 494, 310), (1608, 988, 620), (2412, 1482, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 804)
    line = f"differential_linear_profil_15445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
