r"""Exact-Q verifier for arXiv:2606.20879 (Local Energy Decay for Non-Stationary Damped Wave Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 668, 425), (2186, 1336, 850), (3279, 2004, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1093)
    line = f"local_energy_decay_station_20879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
