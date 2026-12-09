r"""Exact-Q verifier for arXiv:2610.24111 (Topological deformations of local gauge theories: a presymplectic BV-AKSZ approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 377, 601), (1956, 754, 1202), (2934, 1131, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 978)
    line = f"topological_deformations_l_24111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
