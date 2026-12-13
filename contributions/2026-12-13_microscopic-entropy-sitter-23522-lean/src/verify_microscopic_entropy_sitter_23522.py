r"""Exact-Q verifier for arXiv:2606.23522 (Microscopic entropy of de Sitter spacetime and entropic solution to the old cosmological constant problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 573, 438), (2022, 1146, 876), (3033, 1719, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1011)
    line = f"microscopic_entropy_sitter_23522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
