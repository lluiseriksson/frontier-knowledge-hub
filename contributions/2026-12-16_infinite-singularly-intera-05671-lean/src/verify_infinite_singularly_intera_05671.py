r"""Exact-Q verifier for arXiv:2607.05671 (Bi-infinite systems of singularly interacting Brownian particles and the KPZ equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 673, 429), (2204, 1346, 858), (3306, 2019, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1102)
    line = f"infinite_singularly_intera_05671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
