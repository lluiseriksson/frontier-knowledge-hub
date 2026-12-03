"""Exact-Q audit for arXiv:2612.01915 (Xiaodong Li, Mingyuan Ma, Zheyu Zhang):
Closing the Stage Boundary: Inter-Stage Handoff Repair Reduces Over-Refusal in LLM Intention Analysis:
exact rational verification of two-stage serial pipeline false-refusal compounding:
if Stage-1 screening passes a benign query with prob p1 and Stage-2 answers with prob p2,
end-to-end compliance is p1 * p2; repairing handoff leakage p2 -> p2' > p2 strictly lowers
over-refusal rate 1 - p1*p2' < 1 - p1*p2 without touching Stage-1 unsafe blocking!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact 2-stage pipeline benign acceptance p1*p2 and over-refusal 1 - p1*p2:
    for p1, p2_old, p2_new in (
        (Fraction(9, 10), Fraction(7, 10), Fraction(19, 20)),
        (Fraction(19, 20), Fraction(4, 5), Fraction(97, 100)),
        (Fraction(4, 5), Fraction(3, 4), Fraction(9, 10)),
    ):
        assert 0 < p1 <= 1 and 0 <= p2_old < p2_new <= 1
        ref_old = 1 - p1 * p2_old
        ref_new = 1 - p1 * p2_new
        assert ref_new < ref_old
        assert ref_old - ref_new == p1 * (p2_new - p2_old) > 0
    checks.append("ia_handoff_repair:over_refusal_drop=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("IA_HANDOFF_REPAIR:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
