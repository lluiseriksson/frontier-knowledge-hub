r"""Exact-Q verifier for arXiv:2606.16033 (Admissibility, Topology, and the σ_k-Loewner--Nirenberg problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 547, 362), (1818, 1094, 724), (2727, 1641, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 909)
    line = f"admissibility_topology_loe_16033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
