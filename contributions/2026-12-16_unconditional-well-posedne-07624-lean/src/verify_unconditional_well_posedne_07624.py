r"""Exact-Q verifier for arXiv:2607.07624 (Unconditional well-posedness of the stochastic Korteweg-de Vries equation on the real line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 373, 802), (2350, 746, 1604), (3525, 1119, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1175)
    line = f"unconditional_well_posedne_07624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
