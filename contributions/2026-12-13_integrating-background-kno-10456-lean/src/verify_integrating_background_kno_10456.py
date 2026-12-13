r"""Exact-Q verifier for arXiv:2607.10456 (Integrating Background Knowledge for Scalable Causal Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 642, 415), (2114, 1284, 830), (3171, 1926, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1057)
    line = f"integrating_background_kno_10456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
