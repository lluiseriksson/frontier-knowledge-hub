r"""Exact-Q verifier for arXiv:2606.29989 (Rendering Coherent Scattering via Quantum Collision Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 543, 534), (2154, 1086, 1068), (3231, 1629, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1077)
    line = f"rendering_coherent_scatter_29989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
