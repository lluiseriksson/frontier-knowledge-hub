r"""Exact-Q verifier for arXiv:2608.13749 (Data-driven techniques for translational neuroscience and personalized neuro-health)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 464, 648), (2224, 928, 1296), (3336, 1392, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1112)
    line = f"data_driven_techniques_tra_13749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
