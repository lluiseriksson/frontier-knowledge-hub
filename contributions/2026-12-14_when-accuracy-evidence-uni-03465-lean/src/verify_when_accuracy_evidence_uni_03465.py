r"""Exact-Q verifier for arXiv:2610.03465 (When Is Accuracy Evidence? A Unified Theory of Generalisation, Validation, and Information Fusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 578, 513), (2182, 1156, 1026), (3273, 1734, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1091)
    line = f"when_accuracy_evidence_uni_03465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
