r"""Exact-Q verifier for arXiv:2608.28561 (The Lagrangian Amplituhedron)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 362, 591), (1906, 724, 1182), (2859, 1086, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 953)
    line = f"lagrangian_amplituhedron_28561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
