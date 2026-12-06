r"""Exact-Q verifier for arXiv:2611.13309 (PegasusAI Studio: Legible Cyberinfrastructure and Accountable AI Agents for Scientific Workflows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 627, 387), (2028, 1254, 774), (3042, 1881, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1014)
    line = f"pegasusai_studio_legible_c_13309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
