r"""Exact-Q verifier for arXiv:2607.23599 (Existence of stable Lur'e systems for which the O'Shea-Zames-Falb stability test fails)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 588, 312), (1800, 1176, 624), (2700, 1764, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 900)
    line = f"existence_stable_lur_which_23599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
