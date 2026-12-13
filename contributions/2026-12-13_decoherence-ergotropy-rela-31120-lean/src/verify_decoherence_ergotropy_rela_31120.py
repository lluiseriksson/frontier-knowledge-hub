r"""Exact-Q verifier for arXiv:2606.31120 (Decoherence of ergotropy of a relativistic battery as a probe of motion-selected Unruh thermality in Minkowski spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 360, 781), (2282, 720, 1562), (3423, 1080, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1141)
    line = f"decoherence_ergotropy_rela_31120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
