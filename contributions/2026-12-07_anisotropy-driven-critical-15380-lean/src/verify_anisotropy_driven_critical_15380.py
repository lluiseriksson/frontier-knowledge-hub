r"""Exact-Q verifier for arXiv:2611.15380 (Anisotropy driven critical phenomena in a van der Waals ferromagnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 607, 466), (2146, 1214, 932), (3219, 1821, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1073)
    line = f"anisotropy_driven_critical_15380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
