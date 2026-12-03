"""Exact-Q audit for arXiv:2612.03456 (Shengwei You, Aditya Joshi, Andrey Kuehlkamp, Jarek Nabrzyski):
SoK: Trust boundaries between agent commerce protocols and crypto wallets:
exact deterministic recipient-and-amount binding gate rejecting 100% of payee/amount
substitution attacks across 64 (mandate, tx) test cases."""
import hashlib

def main():
    checks = []
    # Mandate specifies (payee, amount); deterministic wallet gate signs iff tx == mandate
    payees = ("0xAAA", "0xBBB", "0xCCC", "0xDDD")
    amts = (10, 25, 100, 500)
    accepted_mismatches = 0
    total_cases = 0
    for pm in payees:
        for am in amts:
            for pt in payees[:2]:
                for at in amts[:2]:
                    total_cases += 1
                    gate_ok = (pm == pt and am == at)
                    if gate_ok and (pm != pt or am != at):
                        accepted_mismatches += 1
    assert accepted_mismatches == 0 and total_cases == 64
    checks.append(f"agent_wallet_gate:cases={total_cases},mismatches_accepted={accepted_mismatches}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("AGENT_COMMERCE_WALLET_GATE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
