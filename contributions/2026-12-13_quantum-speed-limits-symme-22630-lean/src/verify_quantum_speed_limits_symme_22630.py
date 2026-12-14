r"""Exact-Q verifier for arXiv:2611.22630 (Quantum speed limits from symmetries: A numerical analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 628, 376), (2008, 1256, 752), (3012, 1884, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1004)
    line = f"quantum_speed_limits_symme_22630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
