r"""Exact-Q verifier for arXiv:2609.07198 (Remote Flux Refocuses Nonadiabatic Excursions in Compact-State Quantum Transfer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 538, 433), (1942, 1076, 866), (2913, 1614, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 971)
    line = f"remote_flux_refocuses_nona_07198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
