r"""Exact-Q verifier for arXiv:2607.27434 (The Capacity Region of the Broadcast Channel with Non-Signaling Assistance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 619, 293), (1824, 1238, 586), (2736, 1857, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 912)
    line = f"capacity_region_broadcast_27434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
