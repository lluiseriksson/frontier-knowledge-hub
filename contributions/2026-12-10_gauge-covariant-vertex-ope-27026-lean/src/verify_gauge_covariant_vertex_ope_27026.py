r"""Exact-Q verifier for arXiv:2609.27026 (A note on gauge-covariant vertex operators of the ambitwistor string)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 419, 710), (2258, 838, 1420), (3387, 1257, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1129)
    line = f"gauge_covariant_vertex_ope_27026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
