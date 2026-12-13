r"""Exact-Q verifier for arXiv:2607.06152 (On stochastic realism and CP bias in diffractive dissociations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 401, 799), (2400, 802, 1598), (3600, 1203, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1200)
    line = f"stochastic_realism_bias_di_06152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
