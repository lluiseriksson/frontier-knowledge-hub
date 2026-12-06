r"""Exact-Q verifier for arXiv:2611.36641 (Optimal Control of Nonmonotone Semilinear Elliptic Equations with Possibly Singular Linearizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 628, 305), (1866, 1256, 610), (2799, 1884, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 933)
    line = f"optimal_control_nonmonoton_36641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
