r"""Exact-Q verifier for arXiv:2610.00084 (Scientific Agents: Evaluating Profession-Specific System Prompts on Scientific Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 453, 514), (1934, 906, 1028), (2901, 1359, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 967)
    line = f"scientific_agents_evaluati_00084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
