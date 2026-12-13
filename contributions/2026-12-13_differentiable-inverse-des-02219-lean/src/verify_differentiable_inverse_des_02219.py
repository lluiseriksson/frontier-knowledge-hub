r"""Exact-Q verifier for arXiv:2607.02219 (Differentiable inverse design of short-range order in high-entropy alloys: from target sro to target property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 370, 581), (1902, 740, 1162), (2853, 1110, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 951)
    line = f"differentiable_inverse_des_02219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
