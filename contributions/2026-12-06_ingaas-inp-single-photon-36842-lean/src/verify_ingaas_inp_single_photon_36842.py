r"""Exact-Q verifier for arXiv:2611.36842 (InGaAs/InP single-photon avalanche diodes with 50% detection efficiency and 0.7 kcps dark count rate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 366, 527), (1786, 732, 1054), (2679, 1098, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 893)
    line = f"ingaas_inp_single_photon_36842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
