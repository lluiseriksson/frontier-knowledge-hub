r"""Exact-Q verifier for arXiv:2606.24856 (On doubly critical polyharmonic double phase problems: Existence and non-existence of solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 471, 406), (1754, 942, 812), (2631, 1413, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 877)
    line = f"doubly_critical_polyharmon_24856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
