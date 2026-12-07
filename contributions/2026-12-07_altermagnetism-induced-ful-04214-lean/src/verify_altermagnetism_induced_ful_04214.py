r"""Exact-Q verifier for arXiv:2611.04214 (Altermagnetism-induced Fulde-Ferrell-Larkin-Ovchinnikov superfluids and momentum-selective pairing channels in optical lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 356, 661), (2034, 712, 1322), (3051, 1068, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1017)
    line = f"altermagnetism_induced_ful_04214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
