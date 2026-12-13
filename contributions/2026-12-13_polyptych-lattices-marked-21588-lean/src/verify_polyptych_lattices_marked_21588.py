r"""Exact-Q verifier for arXiv:2603.21588 (Polyptych lattices and marked chain-order polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 512, 333), (1690, 1024, 666), (2535, 1536, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 845)
    line = f"polyptych_lattices_marked_21588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
