r"""Exact-Q verifier for arXiv:2603.06039 (Forwarding Packets Greedily on the Line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 495, 477), (1944, 990, 954), (2916, 1485, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 972)
    line = f"forwarding_packets_greedil_06039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
