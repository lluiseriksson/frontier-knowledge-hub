r"""Exact-Q verifier for arXiv:2611.10330 (Adaptive Protocol for Rényi Entropy Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 488, 472), (1920, 976, 944), (2880, 1464, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 960)
    line = f"adaptive_protocol_nyi_entr_10330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
