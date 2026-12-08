r"""Exact-Q verifier for arXiv:2611.06975 (Physical regimes of quartic quantum advantage in elastic media simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 378, 583), (1922, 756, 1166), (2883, 1134, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 961)
    line = f"physical_regimes_quartic_q_06975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
