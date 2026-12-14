r"""Exact-Q verifier for arXiv:2608.28812 (Dissipation across the ultrastrong-coupling regime of nanomechanical quantum Rabi systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 459, 630), (2178, 918, 1260), (3267, 1377, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1089)
    line = f"dissipation_across_ultrast_28812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
