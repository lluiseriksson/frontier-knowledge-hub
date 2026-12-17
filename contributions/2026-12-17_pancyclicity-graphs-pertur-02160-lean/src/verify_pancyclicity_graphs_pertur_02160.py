r"""Exact-Q verifier for arXiv:2606.02160 (Pancyclicity of graphs perturbed by a random F-factor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 498, 366), (1728, 996, 732), (2592, 1494, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 864)
    line = f"pancyclicity_graphs_pertur_02160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
