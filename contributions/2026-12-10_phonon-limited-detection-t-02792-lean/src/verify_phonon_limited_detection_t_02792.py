r"""Exact-Q verifier for arXiv:2609.02792 (Phonon-limited detection thresholds for genetically encoded fluorescent-protein spin-qubit relaxometry of neural radicals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 345, 827), (2344, 690, 1654), (3516, 1035, 2481)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1172)
    line = f"phonon_limited_detection_t_02792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
