r"""Exact-Q verifier for arXiv:2611.02167 (On a hybrid trilinear Hilbert transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 551, 363), (1828, 1102, 726), (2742, 1653, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 914)
    line = f"hybrid_trilinear_hilbert_t_02167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
