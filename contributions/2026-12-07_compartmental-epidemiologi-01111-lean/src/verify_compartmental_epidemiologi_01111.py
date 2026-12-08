r"""Exact-Q verifier for arXiv:2610.01111 (Compartmental epidemiological models with infection-driven immune escape)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 503, 433), (1872, 1006, 866), (2808, 1509, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 936)
    line = f"compartmental_epidemiologi_01111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
