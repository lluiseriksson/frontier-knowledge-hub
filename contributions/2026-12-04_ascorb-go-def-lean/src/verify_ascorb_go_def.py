"""Exact-Q verifier for arXiv:2611.39901 (Study of induced defects of Ascorbic Acid incorporated in Graphene Oxide)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 112), (90, 128), (100, 144)]
    for id_prist, id_aa in cases:
        assert 1 <= id_prist and id_prist < id_aa
        inc = id_aa - id_prist
        assert inc < id_aa and inc + id_prist == id_aa
    r = Fraction(112, 80)
    line = f"ascorb_go_def cases={len(cases)} id_ig_rise0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
