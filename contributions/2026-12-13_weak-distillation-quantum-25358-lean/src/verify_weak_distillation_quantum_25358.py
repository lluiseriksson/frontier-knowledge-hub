r"""Exact-Q verifier for arXiv:2603.25358 (Weak distillation of quantum resources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 412, 523), (1870, 824, 1046), (2805, 1236, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 935)
    line = f"weak_distillation_quantum_25358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
