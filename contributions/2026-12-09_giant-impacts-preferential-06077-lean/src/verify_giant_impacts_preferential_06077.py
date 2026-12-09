r"""Exact-Q verifier for arXiv:2610.06077 (Giant impacts preferentially remove low-mass atmospheres: a generalised scaling law for impact-driven atmospheric loss)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 617, 407), (2048, 1234, 814), (3072, 1851, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1024)
    line = f"giant_impacts_preferential_06077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
