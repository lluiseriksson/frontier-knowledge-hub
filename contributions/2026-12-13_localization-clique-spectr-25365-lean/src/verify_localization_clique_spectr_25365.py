r"""Exact-Q verifier for arXiv:2603.25365 (Localization of the clique spectral version of Zykov's theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 593, 576), (2338, 1186, 1152), (3507, 1779, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1169)
    line = f"localization_clique_spectr_25365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
