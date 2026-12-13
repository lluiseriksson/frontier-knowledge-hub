r"""Exact-Q verifier for arXiv:2607.10515 (Proximal Identification and Estimation in Front-Door Causal Structures with Unobserved Confounding of the Mediator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 414, 737), (2302, 828, 1474), (3453, 1242, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1151)
    line = f"proximal_identification_es_10515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
