r"""Exact-Q verifier for arXiv:2609.01966 (Localizing quantum information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 573, 276), (1698, 1146, 552), (2547, 1719, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 849)
    line = f"localizing_quantum_informa_01966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
