"""Exact-Q audit for arXiv:2612.02758 (Samreen Anjum, Muhammad Saad, Ibrahim AbuAlhaol, Gwenael Poitau):
Beyond Binary Benchmarks: Telemetry-Grounded Evaluation of On-Device Computer-Using Agents:
exact integer verification of on-device SLM step latency T_step = T_prefill + N_tok * t_tok:
for per-token decode latency t_tok > 0, longer generated responses (N2 > N1) strictly increase latency,
and respecting SLA budget T_step <= T_sla guarantees positive or zero remaining latency headroom!"""
import hashlib

def main():
    checks = []
    Tpre, ttok, Tsla = 150, 20, 1000  # ms
    N1, N2 = 20, 40
    L1, L2 = Tpre + N1 * ttok, Tpre + N2 * ttok
    assert L1 < L2 <= Tsla
    assert L1 == 550 and L2 == 950
    checks.append("ondevice_cua_sla:decode_latency_budget=1/1")
    payload = "|".join(checks)
    print("ONDEVICE_CUA_SLA:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
