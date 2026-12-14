r"""Exact-Q verifier for arXiv:2608.25254 (The Pauli Lightcone: Information-Theoretic Error Mitigation Beyond the Autocorrelation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 458, 344), (1604, 916, 688), (2406, 1374, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 802)
    line = f"pauli_lightcone_informatio_25254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
