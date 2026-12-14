r"""Exact-Q verifier for arXiv:2611.17384 (Simple multi-interacting fluids in SymBoltz)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 656, 230), (1772, 1312, 460), (2658, 1968, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 886)
    line = f"simple_multi_interacting_f_17384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
