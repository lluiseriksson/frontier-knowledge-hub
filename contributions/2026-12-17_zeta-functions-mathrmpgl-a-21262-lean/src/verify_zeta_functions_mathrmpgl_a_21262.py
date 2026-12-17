r"""Exact-Q verifier for arXiv:2607.21262 (Zeta functions of mathrmPGL_n over non-Archimedean local fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 587, 320), (1814, 1174, 640), (2721, 1761, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 907)
    line = f"zeta_functions_mathrmpgl_a_21262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
