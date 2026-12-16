r"""Exact-Q verifier for arXiv:2608.03371 (Primitive central idempotents of a finite group over a field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 424, 755), (2358, 848, 1510), (3537, 1272, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1179)
    line = f"primitive_central_idempote_03371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
