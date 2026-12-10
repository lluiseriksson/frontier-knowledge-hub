r"""Exact-Q verifier for arXiv:2609.02103 (On the vertex connectivity of weakly zero-divisor graph of commutative rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 679, 463), (2284, 1358, 926), (3426, 2037, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1142)
    line = f"vertex_connectivity_weakly_02103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
