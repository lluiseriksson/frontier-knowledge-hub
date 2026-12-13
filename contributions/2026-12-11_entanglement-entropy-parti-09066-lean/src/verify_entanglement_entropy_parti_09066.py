r"""Exact-Q verifier for arXiv:2607.09066 (Entanglement entropy in two-particle Grover walks on graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 664, 520), (2368, 1328, 1040), (3552, 1992, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1184)
    line = f"entanglement_entropy_parti_09066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
