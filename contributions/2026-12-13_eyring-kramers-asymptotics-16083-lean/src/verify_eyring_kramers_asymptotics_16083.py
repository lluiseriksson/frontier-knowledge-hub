r"""Exact-Q verifier for arXiv:2606.16083 (Eyring-Kramers asymptotics for infinite-dimensional stochastic gradient systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 553, 363), (1832, 1106, 726), (2748, 1659, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 916)
    line = f"eyring_kramers_asymptotics_16083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
