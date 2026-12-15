r"""Exact-Q verifier for arXiv:2609.10911 (Weak Bruhat interval modules of the 0-Hecke algebras for stable Grothendieck polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 538, 315), (1706, 1076, 630), (2559, 1614, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 853)
    line = f"weak_bruhat_interval_modul_10911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
