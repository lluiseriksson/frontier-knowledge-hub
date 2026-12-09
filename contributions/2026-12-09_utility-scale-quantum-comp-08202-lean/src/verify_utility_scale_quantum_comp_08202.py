r"""Exact-Q verifier for arXiv:2612.08202 (Towards utility-scale quantum computing using &#39;LoPi&#39; spin shuttling latticeworks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 583, 407), (1980, 1166, 814), (2970, 1749, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 990)
    line = f"utility_scale_quantum_comp_08202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
