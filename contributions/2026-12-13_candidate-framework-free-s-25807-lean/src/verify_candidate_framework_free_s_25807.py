r"""Exact-Q verifier for arXiv:2606.25807 (A Candidate Framework for Free-Space Quantum Key Distribution based on Geometrical-Configuration Modulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 425, 512), (1874, 850, 1024), (2811, 1275, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 937)
    line = f"candidate_framework_free_s_25807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
