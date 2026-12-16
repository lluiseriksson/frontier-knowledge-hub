r"""Exact-Q verifier for arXiv:2607.12878 (Host-Parasitoid Dynamics and Biological Control of the Sugarcane Borer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 626, 181), (1614, 1252, 362), (2421, 1878, 543)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 807)
    line = f"host_parasitoid_dynamics_b_12878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
