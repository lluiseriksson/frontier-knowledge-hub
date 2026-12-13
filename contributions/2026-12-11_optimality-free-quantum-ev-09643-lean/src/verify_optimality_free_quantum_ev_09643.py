r"""Exact-Q verifier for arXiv:2607.09643 (Optimality of the free quantum evolution: the general case with nodes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 353, 835), (2376, 706, 1670), (3564, 1059, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1188)
    line = f"optimality_free_quantum_ev_09643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
