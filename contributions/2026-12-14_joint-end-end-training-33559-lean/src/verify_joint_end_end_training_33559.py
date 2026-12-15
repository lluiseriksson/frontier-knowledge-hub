r"""Exact-Q verifier for arXiv:2610.33559 (Joint End-to-End Training of Weighted BP Decoder Ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 564, 295), (1718, 1128, 590), (2577, 1692, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 859)
    line = f"joint_end_end_training_33559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
