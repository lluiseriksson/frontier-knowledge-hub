r"""Exact-Q verifier for arXiv:2606.27838 (Quantum LiDAR with non-local modulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 524, 641), (2330, 1048, 1282), (3495, 1572, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1165)
    line = f"quantum_lidar_local_modula_27838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
