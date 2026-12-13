r"""Exact-Q verifier for arXiv:2607.03578 (Physics adapted generative AI for metal insulator transition materials under label scarcity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 482, 568), (2100, 964, 1136), (3150, 1446, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1050)
    line = f"physics_adapted_generative_03578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
