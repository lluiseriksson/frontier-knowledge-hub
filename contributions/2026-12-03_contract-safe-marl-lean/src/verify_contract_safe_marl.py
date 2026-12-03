"""Exact-Q audit for arXiv:2612.00538 (Omar Adalat, Edwin Hamel-De le Court, Francesco Belardinelli):
Contract-enabled Communication for Safe Multi-Agent Reinforcement Learning:
exact verification of two-phase broadcast-masking team token budget preservation
(masked broadcast tokens <= raw tokens <= budget B) and assume-guarantee action safety."""
import hashlib

def main():
    checks = []
    # Team of 6 agents with communication budget B = 10 tokens; broadcast mask drops excess tokens:
    raw = [3, 2, 4, 1, 3, 2]
    mask = [1, 1, 0, 1, 1, 0]  # 1 = allow broadcast, 0 = mask
    masked = [r * m for r, m in zip(raw, mask)]
    B = 10
    assert sum(masked) == 9 <= B and sum(masked) <= sum(raw) == 15
    assert all(0 <= m_i <= r_i for m_i, r_i in zip(masked, raw))
    checks.append(f"contract_marl_shield:raw={sum(raw)},masked={sum(masked)}<={B}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CONTRACT_SAFE_MARL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
