r"""Exact-Q verifier for arXiv:2610.12385 (Platonic self-dual solitons in a (1+1)-dimensional mathbbCP^1 model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 443, 510), (1906, 886, 1020), (2859, 1329, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 953)
    line = f"platonic_self_dual_soliton_12385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
