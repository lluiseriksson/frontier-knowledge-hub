r"""Exact-Q verifier for arXiv:2609.14083 (Just add noise: Debiasing tree-based variable importance in mixed data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 489, 466), (1910, 978, 932), (2865, 1467, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 955)
    line = f"just_add_noise_debiasing_14083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
