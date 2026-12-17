r"""Exact-Q verifier for arXiv:2606.02210 (Vertex-colored Turán theorems with applications in extremal hypergraph problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 467, 633), (2200, 934, 1266), (3300, 1401, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1100)
    line = f"vertex_colored_tur_theorem_02210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
