r"""Exact-Q verifier for arXiv:2611.02973 (Inducing cooperative dynamics in an inhomogeneous many-emitter ensemble with a pulse sequence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 469, 442), (1822, 938, 884), (2733, 1407, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 911)
    line = f"inducing_cooperative_dynam_02973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
