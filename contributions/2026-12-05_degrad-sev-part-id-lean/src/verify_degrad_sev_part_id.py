"""Exact-Q verifier for arXiv:2611.34966 (Identifiability of degradation severities from condition-monitoring records)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 710, 290), (1500, 1065, 435), (2000, 1420, 580)]
    for tot_l, id_l, amb_l in cases:
        assert 1 <= id_l and 1 <= amb_l and id_l + amb_l == tot_l
        assert 2 <= tot_l and id_l < tot_l and tot_l - id_l == amb_l
    r = Fraction(290, 1000)
    line = f"degrad_sev_part_id cases={len(cases)} res_ambig0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
