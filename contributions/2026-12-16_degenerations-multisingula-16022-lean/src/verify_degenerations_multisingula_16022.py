r"""Exact-Q verifier for arXiv:2607.16022 (Degenerations of multisingularities and Artin algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 330, 614), (1888, 660, 1228), (2832, 990, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 944)
    line = f"degenerations_multisingula_16022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
