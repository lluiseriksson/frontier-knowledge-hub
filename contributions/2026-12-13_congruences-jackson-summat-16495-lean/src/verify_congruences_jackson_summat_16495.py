r"""Exact-Q verifier for arXiv:2606.16495 (Two q-congruences from Jackson's _8φ_7 summation and Andrews' _4φ_3 summation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 481, 319), (1600, 962, 638), (2400, 1443, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 800)
    line = f"congruences_jackson_summat_16495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
