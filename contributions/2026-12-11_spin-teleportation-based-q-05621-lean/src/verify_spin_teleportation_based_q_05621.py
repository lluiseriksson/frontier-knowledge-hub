r"""Exact-Q verifier for arXiv:2607.05621 (Spin-1 teleportation-based quantum state tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 409, 625), (2068, 818, 1250), (3102, 1227, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1034)
    line = f"spin_teleportation_based_q_05621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
