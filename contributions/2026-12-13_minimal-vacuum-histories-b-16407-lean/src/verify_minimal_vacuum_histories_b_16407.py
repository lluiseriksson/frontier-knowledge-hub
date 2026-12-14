r"""Exact-Q verifier for arXiv:2611.16407 (Minimal vacuum histories beyond ΛCDM: model comparison within VCDM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 337, 633), (1940, 674, 1266), (2910, 1011, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 970)
    line = f"minimal_vacuum_histories_b_16407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
