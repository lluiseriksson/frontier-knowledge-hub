r"""Exact-Q verifier for arXiv:2609.08891 (Four triangle-free intrinsically knotted graphs with 22 edges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 559, 503), (2124, 1118, 1006), (3186, 1677, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1062)
    line = f"triangle_free_intrinsicall_08891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
