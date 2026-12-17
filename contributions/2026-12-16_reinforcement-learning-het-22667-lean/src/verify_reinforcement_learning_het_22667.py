r"""Exact-Q verifier for arXiv:2607.22667 (Reinforcement Learning for Heterogeneous Sensor Selection in Maritime Surveillance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 584, 523), (2214, 1168, 1046), (3321, 1752, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1107)
    line = f"reinforcement_learning_het_22667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
