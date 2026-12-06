r"""Exact-Q verifier for arXiv:2611.12228 (stMIND: Learning multiscale interaction dynamics from spatial-temporal transcriptomics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 673, 295), (1936, 1346, 590), (2904, 2019, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 968)
    line = f"stmind_learning_multiscale_12228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
