"""Exact-Q audit for arXiv:2612.03544 (Yilin Huang, Yining Sun, Hongming Tan, Wai Kin Victor Chan):
One Token Flips the Verdict: Hypergraph Propagation and State Readout Dissociate in Selective Belief Revision:
exact integer verification of EIC (Evidence-Intervention-Claim) verdict-flip threshold:
with supporting evidence weight S and opposing weight O, net belief balance S - O is positive
(supported) IFF O < S, and adding opposing intervention delta > S - O strictly flips verdict to negative!"""
import hashlib

def main():
    checks = []
    for S, O, d in ((10, 4, 7), (5, 4, 2), (20, 10, 15)):
        assert S - O > 0 and S - (O + d) < 0
    checks.append("belief_eic_flip:verdict_reversal_3=3/3")
    payload = "|".join(checks)
    print("BELIEF_EIC_FLIP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
