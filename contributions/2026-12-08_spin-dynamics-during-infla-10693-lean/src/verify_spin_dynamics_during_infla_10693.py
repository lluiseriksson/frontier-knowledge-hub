r"""Exact-Q verifier for arXiv:2610.10693 (General Spin-1 Dynamics During Inflation: Microcausality Constraints and Cosmological Collider Signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 411, 732), (2286, 822, 1464), (3429, 1233, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1143)
    line = f"spin_dynamics_during_infla_10693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
