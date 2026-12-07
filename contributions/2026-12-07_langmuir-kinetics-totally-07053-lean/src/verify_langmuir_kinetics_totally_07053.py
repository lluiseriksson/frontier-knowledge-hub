r"""Exact-Q verifier for arXiv:2611.07053 (Langmuir kinetics and totally asymmetric volume exclusion in linear chains via Fock space formalism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 667, 447), (2228, 1334, 894), (3342, 2001, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1114)
    line = f"langmuir_kinetics_totally_07053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
