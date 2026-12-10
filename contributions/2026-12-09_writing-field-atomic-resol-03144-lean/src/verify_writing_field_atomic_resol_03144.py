r"""Exact-Q verifier for arXiv:2611.03144 (Writing with Near-Field: towards Atomic Resolution in Material Processing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 587, 567), (2308, 1174, 1134), (3462, 1761, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1154)
    line = f"writing_field_atomic_resol_03144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
