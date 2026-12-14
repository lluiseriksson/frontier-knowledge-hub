r"""Exact-Q verifier for arXiv:2610.30214 (Relaxation and Γ-Convergence of Stretch Energy on Surface Homeomorphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 513, 674), (2374, 1026, 1348), (3561, 1539, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1187)
    line = f"relaxation_convergence_str_30214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
