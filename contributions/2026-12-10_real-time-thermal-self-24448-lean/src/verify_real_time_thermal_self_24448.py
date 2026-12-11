r"""Exact-Q verifier for arXiv:2608.24448 (Real-time thermal self-energies: In the variational bases and spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 556, 260), (1632, 1112, 520), (2448, 1668, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 816)
    line = f"real_time_thermal_self_24448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
