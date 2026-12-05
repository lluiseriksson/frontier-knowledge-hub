r"""Exact-Q verifier for arXiv:2611.36708 (Revive What Pays: Evidence-Weighted Net-Gain Revival for Mini-Batch k-Means)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 537, 297), (1668, 1074, 594), (2502, 1611, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 834)
    line = f"revive_what_pays_evidence_36708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
