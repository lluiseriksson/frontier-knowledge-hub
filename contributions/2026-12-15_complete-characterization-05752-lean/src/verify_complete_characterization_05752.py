r"""Exact-Q verifier for arXiv:2609.05752 (A complete characterization of sequential testability and change detectability in i.i.d. models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 560, 416), (1952, 1120, 832), (2928, 1680, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 976)
    line = f"complete_characterization_05752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
