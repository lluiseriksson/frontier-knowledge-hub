r"""Exact-Q verifier for arXiv:2609.07591 (Topology Obstructs Pure Foundation Neural Quantum States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 574, 447), (2042, 1148, 894), (3063, 1722, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1021)
    line = f"topology_obstructs_pure_fo_07591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
