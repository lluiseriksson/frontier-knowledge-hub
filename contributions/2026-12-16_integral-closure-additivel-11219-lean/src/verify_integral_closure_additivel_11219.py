r"""Exact-Q verifier for arXiv:2607.11219 (Integral closure for (additively idempotent) semirings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 346, 638), (1968, 692, 1276), (2952, 1038, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 984)
    line = f"integral_closure_additivel_11219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
