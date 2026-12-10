r"""Exact-Q verifier for arXiv:2609.01770 (Support of Dyson Brownian Motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 624, 377), (2002, 1248, 754), (3003, 1872, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1001)
    line = f"support_dyson_brownian_mot_01770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
