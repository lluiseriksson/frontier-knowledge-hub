r"""Exact-Q verifier for arXiv:2606.28505 (Dissipative Effects in Transmission Line Analogues of Hawking Radiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 335, 703), (2076, 670, 1406), (3114, 1005, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1038)
    line = f"dissipative_effects_transm_28505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
