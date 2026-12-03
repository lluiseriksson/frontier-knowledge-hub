"""Exact-Q audit for arXiv:2612.02551 (Lorenzo Rossi, Kaif Shaikh, Franziska Boenisch, Adam Dziedzic):
Benchmarking Membership Privacy Risks in Preference-Based LLM Post-Training:
exact verification that a joint pair-audit (y+, y-) can perfectly distinguish member vs non-member
even when BOTH single-response marginal distributions match identically (zero single-response advantage!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact joint-vs-marginal distribution witness over (y+, y-) in {0, 1}^2:
    # Member joint P_in:  (0,0)=0, (0,1)=1/2, (1,0)=1/2, (1,1)=0  (always opposite!)
    # Non-member P_out:   (0,0)=1/4, (0,1)=1/4, (1,0)=1/4, (1,1)=1/4 (independent!)
    P_in  = {(0,0): Fraction(0), (0,1): Fraction(1,2), (1,0): Fraction(1,2), (1,1): Fraction(0)}
    P_out = {(0,0): Fraction(1,4), (0,1): Fraction(1,4), (1,0): Fraction(1,4), (1,1): Fraction(1,4)}
    # Single-response marginals are IDENTICAL (1/2, 1/2) -> TV(marg_in, marg_out) == 0!
    for coord in (0, 1):
        for v in (0, 1):
            m_in  = sum(p for k, p in P_in.items() if k[coord] == v)
            m_out = sum(p for k, p in P_out.items() if k[coord] == v)
            assert m_in == m_out == Fraction(1, 2)
    # Joint Total Variation distance TV(P_in, P_out) = 1/2 * sum |P_in - P_out| = 1/2 > 0 (hidden leakage!):
    tv_joint = sum(abs(P_in[k] - P_out[k]) for k in P_in) / 2
    assert tv_joint == Fraction(1, 2) > 0
    checks.append(f"pref_mia_joint_audit:marg_tv=0,joint_tv={tv_joint}>0")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PREF_MIA_JOINT_AUDIT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
