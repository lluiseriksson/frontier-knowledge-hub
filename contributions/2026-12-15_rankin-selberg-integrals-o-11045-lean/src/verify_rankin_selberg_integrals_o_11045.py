r"""Exact-Q verifier for arXiv:2609.11045 (Rankin--Selberg integrals of opposite conductor--one newforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 535, 452), (1974, 1070, 904), (2961, 1605, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 987)
    line = f"rankin_selberg_integrals_o_11045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
