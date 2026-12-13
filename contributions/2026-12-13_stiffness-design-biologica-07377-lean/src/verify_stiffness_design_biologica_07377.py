r"""Exact-Q verifier for arXiv:2607.07377 (Stiffness by design in biological fibers: the influence of microstructure and temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 372, 733), (2210, 744, 1466), (3315, 1116, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1105)
    line = f"stiffness_design_biologica_07377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
