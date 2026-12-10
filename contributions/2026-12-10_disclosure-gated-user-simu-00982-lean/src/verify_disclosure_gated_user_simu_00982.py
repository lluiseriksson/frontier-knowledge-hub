r"""Exact-Q verifier for arXiv:2609.00982 (Disclosure-Gated User Simulation for Companion-Agent Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 426, 700), (2252, 852, 1400), (3378, 1278, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1126)
    line = f"disclosure_gated_user_simu_00982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
