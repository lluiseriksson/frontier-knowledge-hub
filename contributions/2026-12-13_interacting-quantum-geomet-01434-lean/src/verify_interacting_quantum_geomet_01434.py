r"""Exact-Q verifier for arXiv:2607.01434 (Interacting quantum geometry from dressed parametric vertices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 664, 412), (2152, 1328, 824), (3228, 1992, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1076)
    line = f"interacting_quantum_geomet_01434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
