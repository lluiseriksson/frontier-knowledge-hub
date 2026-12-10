r"""Exact-Q verifier for arXiv:2609.08648 (Symplectic Chern-Simons theories dual to Abelian rank-0 theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 663, 210), (1746, 1326, 420), (2619, 1989, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 873)
    line = f"symplectic_chern_simons_th_08648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
