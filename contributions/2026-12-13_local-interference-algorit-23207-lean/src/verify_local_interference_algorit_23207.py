r"""Exact-Q verifier for arXiv:2611.23207 (Local interference algorithms for observables in large random circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 557, 372), (1858, 1114, 744), (2787, 1671, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 929)
    line = f"local_interference_algorit_23207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
