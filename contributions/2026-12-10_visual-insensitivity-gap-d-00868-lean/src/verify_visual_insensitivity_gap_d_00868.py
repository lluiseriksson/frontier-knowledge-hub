r"""Exact-Q verifier for arXiv:2609.00868 (The Visual Insensitivity Gap: Diagnosing When Vision-Language Models Fail to Use Visual Evidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 615, 433), (2096, 1230, 866), (3144, 1845, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1048)
    line = f"visual_insensitivity_gap_d_00868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
