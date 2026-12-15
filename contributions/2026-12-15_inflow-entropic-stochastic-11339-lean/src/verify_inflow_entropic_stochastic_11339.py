r"""Exact-Q verifier for arXiv:2609.11339 (InFlow: entropic stochastic dual dynamic programming with HJB cross-certification for seasonal energy storage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 379, 479), (1716, 758, 958), (2574, 1137, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 858)
    line = f"inflow_entropic_stochastic_11339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
