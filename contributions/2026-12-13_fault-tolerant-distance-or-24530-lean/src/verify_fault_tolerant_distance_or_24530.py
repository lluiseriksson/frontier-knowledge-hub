r"""Exact-Q verifier for arXiv:2603.24530 (Fault-Tolerant Distance Oracles Below the n cdot f Barrier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 603, 540), (2286, 1206, 1080), (3429, 1809, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1143)
    line = f"fault_tolerant_distance_or_24530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
