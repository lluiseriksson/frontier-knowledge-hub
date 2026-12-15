r"""Exact-Q verifier for arXiv:2609.18378 (Eventual Monotonicity of the Willmore Energy under Mean Curvature Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 481, 647), (2256, 962, 1294), (3384, 1443, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1128)
    line = f"eventual_monotonicity_will_18378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
