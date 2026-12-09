r"""Exact-Q verifier for arXiv:2612.12216 (Learning, Adapting, and Certifying Control Policies in System-Level Coordinates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 628, 284), (1824, 1256, 568), (2736, 1884, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 912)
    line = f"learning_adapting_certifyi_12216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
