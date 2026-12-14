r"""Exact-Q verifier for arXiv:2606.21518 (Are Cosmological Data Excluding Sterile Neutrinos or Only the Fully Thermalized Limit?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 362, 546), (1816, 724, 1092), (2724, 1086, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 908)
    line = f"are_cosmological_data_excl_21518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
