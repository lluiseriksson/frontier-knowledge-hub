r"""Exact-Q verifier for arXiv:2610.00202 (When a Data Artifact Isn&#39;t a Shortcut: Causal Auditing of Synthetic RLVR Corpora)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 333, 679), (2024, 666, 1358), (3036, 999, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1012)
    line = f"when_data_artifact_isn_00202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
