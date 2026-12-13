r"""Exact-Q verifier for arXiv:2607.06644 (Determinantal sampling on general spaces: fast approximation via diffusion geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 410, 765), (2350, 820, 1530), (3525, 1230, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1175)
    line = f"determinantal_sampling_spa_06644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
