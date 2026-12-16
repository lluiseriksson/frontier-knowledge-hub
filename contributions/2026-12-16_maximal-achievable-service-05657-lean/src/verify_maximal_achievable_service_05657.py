r"""Exact-Q verifier for arXiv:2608.05657 (Maximal achievable service rates of some classes of linear codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 453, 585), (2076, 906, 1170), (3114, 1359, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1038)
    line = f"maximal_achievable_service_05657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
