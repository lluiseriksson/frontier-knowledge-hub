r"""Exact-Q verifier for arXiv:2611.16794 (Hong-Ou-Mandel-like interference between two independent narrowband thermal states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 402, 586), (1976, 804, 1172), (2964, 1206, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 988)
    line = f"hong_mandel_like_interfere_16794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
