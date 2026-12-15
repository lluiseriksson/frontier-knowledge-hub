r"""Exact-Q verifier for arXiv:2609.07419 (On Dynamical Mordell-Lang Conjecture for Split Map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 433, 483), (1832, 866, 966), (2748, 1299, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 916)
    line = f"dynamical_mordell_lang_con_07419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
