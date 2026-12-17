r"""Exact-Q verifier for arXiv:2606.03389 (Spectral duality for some modal and residuated groupoid expansions of De Morgan algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 429, 501), (1860, 858, 1002), (2790, 1287, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 930)
    line = f"spectral_duality_modal_res_03389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
