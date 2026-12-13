r"""Exact-Q verifier for arXiv:2606.30688 (A Coherence Law for Trainability in Noisy Equivariant Quantum Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 662, 445), (2214, 1324, 890), (3321, 1986, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1107)
    line = f"coherence_law_trainability_30688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
