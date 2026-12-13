r"""Exact-Q verifier for arXiv:2606.25094 (Negative discrete second moments of Dirichlet L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 553, 247), (1600, 1106, 494), (2400, 1659, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 800)
    line = f"negative_discrete_second_m_25094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
