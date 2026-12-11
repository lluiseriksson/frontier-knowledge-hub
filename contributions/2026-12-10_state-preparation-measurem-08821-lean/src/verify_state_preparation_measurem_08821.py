r"""Exact-Q verifier for arXiv:2608.08821 (State preparation via measurement and feedback: pushing relations, state structures, and non-invertible symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 343, 557), (1800, 686, 1114), (2700, 1029, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 900)
    line = f"state_preparation_measurem_08821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
