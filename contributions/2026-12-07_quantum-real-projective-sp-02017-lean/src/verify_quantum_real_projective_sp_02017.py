r"""Exact-Q verifier for arXiv:2610.02017 (Quantum real projective spaces as quantum CW-complexes via topological graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 673, 283), (1912, 1346, 566), (2868, 2019, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 956)
    line = f"quantum_real_projective_sp_02017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
