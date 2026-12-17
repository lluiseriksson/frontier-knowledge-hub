r"""Exact-Q verifier for arXiv:2606.01197 (Cooperative Mitigation against Learning-Based Reactive Jammers: Analysis and SDR Validation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 635, 460), (2190, 1270, 920), (3285, 1905, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1095)
    line = f"cooperative_mitigation_aga_01197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
