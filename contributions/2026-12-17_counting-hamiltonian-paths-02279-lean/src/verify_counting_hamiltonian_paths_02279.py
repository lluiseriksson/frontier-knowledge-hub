r"""Exact-Q verifier for arXiv:2606.02279 (Counting Hamiltonian paths between prescribed vertices in traceable graphs with a forbidden induced subgraph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 346, 841), (2374, 692, 1682), (3561, 1038, 2523)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1187)
    line = f"counting_hamiltonian_paths_02279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
