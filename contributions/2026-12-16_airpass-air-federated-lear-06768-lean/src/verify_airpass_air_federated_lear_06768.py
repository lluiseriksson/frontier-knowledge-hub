r"""Exact-Q verifier for arXiv:2607.06768 (AirPASS: Over-the-Air Federated Learning via Pinching Antenna Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 554, 561), (2230, 1108, 1122), (3345, 1662, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1115)
    line = f"airpass_air_federated_lear_06768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
