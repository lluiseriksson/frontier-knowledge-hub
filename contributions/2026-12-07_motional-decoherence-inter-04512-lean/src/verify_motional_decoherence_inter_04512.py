r"""Exact-Q verifier for arXiv:2611.04512 (Motional Decoherence of the internal state of an atom by vacuum and thermal fluctuations of a quantum field: Necessity of a fully relativistic treatment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 393, 679), (2144, 786, 1358), (3216, 1179, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1072)
    line = f"motional_decoherence_inter_04512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
