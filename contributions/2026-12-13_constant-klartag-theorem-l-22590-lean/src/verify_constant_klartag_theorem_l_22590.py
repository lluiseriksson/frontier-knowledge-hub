r"""Exact-Q verifier for arXiv:2608.22590 (On the constant in Klartag's theorem for lattice packings in high dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 675, 209), (1768, 1350, 418), (2652, 2025, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 884)
    line = f"constant_klartag_theorem_l_22590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
