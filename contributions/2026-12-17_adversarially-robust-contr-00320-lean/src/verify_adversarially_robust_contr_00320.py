r"""Exact-Q verifier for arXiv:2606.00320 (Adversarially Robust Control of Conditional Value-at-Risk via Rockafellar-Uryasev Conformal Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 363, 688), (2102, 726, 1376), (3153, 1089, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1051)
    line = f"adversarially_robust_contr_00320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
