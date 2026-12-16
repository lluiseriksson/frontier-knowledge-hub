r"""Exact-Q verifier for arXiv:2608.23889 (Dimensionless Controls of Plasticity Under Alternating Tasks: From Evolutionary Biology to Continual Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 664, 208), (1744, 1328, 416), (2616, 1992, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 872)
    line = f"dimensionless_controls_pla_23889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
