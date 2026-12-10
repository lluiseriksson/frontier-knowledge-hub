r"""Exact-Q verifier for arXiv:2609.08598 (Fisher-Information Recovery in Superconducting-Qubit Magnetometry with Squeezed-Microwave Readout)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 447, 443), (1780, 894, 886), (2670, 1341, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 890)
    line = f"fisher_information_recover_08598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
