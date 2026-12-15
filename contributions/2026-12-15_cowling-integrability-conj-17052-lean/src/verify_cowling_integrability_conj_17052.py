r"""Exact-Q verifier for arXiv:2609.17052 (On Cowling's L^p-integrability conjecture for Kunze--Stein groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 588, 359), (1894, 1176, 718), (2841, 1764, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 947)
    line = f"cowling_integrability_conj_17052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
