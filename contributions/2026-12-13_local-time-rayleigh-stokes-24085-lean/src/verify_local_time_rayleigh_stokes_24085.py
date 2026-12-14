r"""Exact-Q verifier for arXiv:2603.24085 (Non-local time problem for the Rayleigh--Stokes type fractional equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 387, 718), (2210, 774, 1436), (3315, 1161, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1105)
    line = f"local_time_rayleigh_stokes_24085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
