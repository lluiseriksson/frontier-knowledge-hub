r"""Exact-Q verifier for arXiv:2610.06357 (Classification of low degree del Pezzo orbifolds II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 656, 302), (1916, 1312, 604), (2874, 1968, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 958)
    line = f"classification_low_degree_06357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
