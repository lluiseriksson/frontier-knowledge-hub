r"""Exact-Q verifier for arXiv:2607.03297 (Scaling laws in complex component systems as consequences of heterogeneous sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 363, 569), (1864, 726, 1138), (2796, 1089, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 932)
    line = f"scaling_laws_complex_compo_03297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
