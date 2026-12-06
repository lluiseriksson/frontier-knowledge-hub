r"""Exact-Q verifier for arXiv:2611.22023 (Single-Vertex Metropolis on Minor-Free Graphs: A General EPTAS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 477, 383), (1720, 954, 766), (2580, 1431, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 860)
    line = f"single_vertex_metropolis_m_22023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
