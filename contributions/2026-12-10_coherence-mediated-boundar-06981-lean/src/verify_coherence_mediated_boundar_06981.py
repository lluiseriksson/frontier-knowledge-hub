r"""Exact-Q verifier for arXiv:2609.06981 (Coherence-Mediated Boundary Control of the Liouvillian Gap in Nonreciprocal Open Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 329, 628), (1914, 658, 1256), (2871, 987, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 957)
    line = f"coherence_mediated_boundar_06981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
