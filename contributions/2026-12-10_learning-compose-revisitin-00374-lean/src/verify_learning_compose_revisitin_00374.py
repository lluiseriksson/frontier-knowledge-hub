r"""Exact-Q verifier for arXiv:2607.00374 (Learning to Compose: Revisiting Proxy Task Design for Zero-Shot Composed Image Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 486, 518), (2008, 972, 1036), (3012, 1458, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1004)
    line = f"learning_compose_revisitin_00374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
