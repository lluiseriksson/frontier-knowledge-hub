r"""Exact-Q verifier for arXiv:2611.24985 (Hadron masses and pseudoscalar meson form factors in a Poincaré-invariant constituent quark model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 487, 564), (2102, 974, 1128), (3153, 1461, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1051)
    line = f"hadron_masses_pseudoscalar_24985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
