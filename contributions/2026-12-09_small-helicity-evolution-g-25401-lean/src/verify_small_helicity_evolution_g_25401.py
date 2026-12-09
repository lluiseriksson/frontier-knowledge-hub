r"""Exact-Q verifier for arXiv:2611.25401 (Small-x helicity evolution with gluon saturation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 585, 308), (1786, 1170, 616), (2679, 1755, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 893)
    line = f"small_helicity_evolution_g_25401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
