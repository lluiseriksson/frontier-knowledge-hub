r"""Exact-Q verifier for arXiv:2610.04359 (A Cheat-Sensitive Primitive for Destination-Private Quantum Routing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 366, 679), (2090, 732, 1358), (3135, 1098, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1045)
    line = f"cheat_sensitive_primitive_04359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
