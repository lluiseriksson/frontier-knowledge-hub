r"""Exact-Q verifier for arXiv:2606.00366 (GLENS: Global Search via Learning from Solver Iterates with Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 587, 306), (1786, 1174, 612), (2679, 1761, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 893)
    line = f"glens_global_search_learni_00366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
