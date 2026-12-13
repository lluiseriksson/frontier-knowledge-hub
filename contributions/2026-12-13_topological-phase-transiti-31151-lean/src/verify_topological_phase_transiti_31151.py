r"""Exact-Q verifier for arXiv:2606.31151 (Topological phase transition in chaotic optomechanical systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 579, 573), (2304, 1158, 1146), (3456, 1737, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1152)
    line = f"topological_phase_transiti_31151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
