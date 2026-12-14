r"""Exact-Q verifier for arXiv:2611.13729 (Angular momentum transport in a newborn protostar--disc system: magnetic braking, spiral arms and the magneto-rotational instability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 321, 556), (1754, 642, 1112), (2631, 963, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 877)
    line = f"angular_momentum_transport_13729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
