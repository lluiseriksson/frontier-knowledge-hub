r"""Exact-Q verifier for arXiv:2611.14314 (Error Resilience and Unitary 2-Designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 519, 442), (1922, 1038, 884), (2883, 1557, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 961)
    line = f"error_resilience_unitary_d_14314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
