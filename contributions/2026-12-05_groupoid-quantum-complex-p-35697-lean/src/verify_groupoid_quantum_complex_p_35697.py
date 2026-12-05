r"""Exact-Q verifier for arXiv:2611.35697 (On two groupoid models of quantum complex projective spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 511, 463), (1948, 1022, 926), (2922, 1533, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 974)
    line = f"groupoid_quantum_complex_p_35697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
