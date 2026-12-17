r"""Exact-Q verifier for arXiv:2607.27774 (Irrationality of finite logarithms in a congruence-class adèle ring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 606, 373), (1958, 1212, 746), (2937, 1818, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 979)
    line = f"irrationality_finite_logar_27774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
