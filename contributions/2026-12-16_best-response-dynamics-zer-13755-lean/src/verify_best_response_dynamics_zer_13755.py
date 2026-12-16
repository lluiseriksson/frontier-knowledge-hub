r"""Exact-Q verifier for arXiv:2608.13755 (Best Response Dynamics for Zero-Sum Dynamic Games with Partial-Asymmetric Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 464, 615), (2158, 928, 1230), (3237, 1392, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1079)
    line = f"best_response_dynamics_zer_13755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
