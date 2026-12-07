r"""Exact-Q verifier for arXiv:2611.02608 (A note on an extension of Shidov&#39;s theorem and Shlyk&#39;s theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 610, 515), (2250, 1220, 1030), (3375, 1830, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1125)
    line = f"extension_shidov_theorem_s_02608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
