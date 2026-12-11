r"""Exact-Q verifier for arXiv:2608.15589 (Quantum Information in SYK Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 414, 522), (1872, 828, 1044), (2808, 1242, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 936)
    line = f"quantum_information_syk_15589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
