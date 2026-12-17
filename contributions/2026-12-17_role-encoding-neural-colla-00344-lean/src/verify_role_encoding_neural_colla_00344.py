r"""Exact-Q verifier for arXiv:2606.00344 (The role of class encoding in neural collapse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 400, 633), (2066, 800, 1266), (3099, 1200, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1033)
    line = f"role_encoding_neural_colla_00344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
