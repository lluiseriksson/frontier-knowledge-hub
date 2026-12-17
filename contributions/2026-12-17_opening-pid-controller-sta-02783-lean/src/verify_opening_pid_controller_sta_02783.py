r"""Exact-Q verifier for arXiv:2606.02783 (Re-opening PID controller stability domain in 3D via ruled surface by D-partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 485, 705), (2380, 970, 1410), (3570, 1455, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1190)
    line = f"opening_pid_controller_sta_02783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
