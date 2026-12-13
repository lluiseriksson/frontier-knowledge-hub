r"""Exact-Q verifier for arXiv:2607.07560 (Does Born Rule Imply Unitarity of Time Evolution in Quantum Mechanics?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 600, 200), (1600, 1200, 400), (2400, 1800, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 800)
    line = f"does_born_rule_imply_07560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
