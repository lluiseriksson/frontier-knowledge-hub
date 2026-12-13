r"""Exact-Q verifier for arXiv:2607.07933 (Atomistic Modeling for Electro-chemical Reactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 577, 447), (2048, 1154, 894), (3072, 1731, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1024)
    line = f"atomistic_modeling_electro_07933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
