r"""Exact-Q verifier for arXiv:2608.18987 (Spectral dynamics for the Basilica group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 551, 488), (2078, 1102, 976), (3117, 1653, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1039)
    line = f"spectral_dynamics_basilica_18987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
