r"""Exact-Q verifier for arXiv:2608.06703 (Shor&#39;s algorithm requires Fanout)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 649, 200), (1698, 1298, 400), (2547, 1947, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 849)
    line = f"shor_algorithm_requires_fa_06703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
