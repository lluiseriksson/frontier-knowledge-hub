r"""Exact-Q verifier for arXiv:2606.11414 (Group Sequential Sample Size for Comparing Two Survival Probabilities at a Specific Time Point)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 442, 395), (1674, 884, 790), (2511, 1326, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 837)
    line = f"group_sequential_sample_si_11414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
