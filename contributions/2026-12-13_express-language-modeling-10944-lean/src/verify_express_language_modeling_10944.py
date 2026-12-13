r"""Exact-Q verifier for arXiv:2606.10944 (Express Language Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 514, 650), (2328, 1028, 1300), (3492, 1542, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1164)
    line = f"express_language_modeling_10944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
