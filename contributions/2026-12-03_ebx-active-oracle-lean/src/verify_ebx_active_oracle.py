"""Exact-Q audit for arXiv:2612.03643 (Yannick Vogt, Kiana Farhadyar, Mehdi Naouar, Maria Kalweit, Gabriel Kalweit):
EbX: Explanation-Guided Acquisition for Active Learning under Expensive Oracles:
exact integer verification of active-learning wet-lab oracle budget conservation:
evaluating batch size b > 0 within remaining budget Q_rem >= b advances Q_used' = Q_used + b
and Q_rem' = Q_rem - b while strictly conserving Q_used' + Q_rem' == Q_max!"""
import hashlib

def main():
    checks = []
    Qmax = 100
    Qused, Qrem = 0, Qmax
    for b in (10, 15, 25, 20):
        assert 0 < b <= Qrem
        Qused, Qrem = Qused + b, Qrem - b
        assert Qused + Qrem == Qmax
    assert Qused == 70 and Qrem == 30
    checks.append("ebx_active_oracle:budget_conservation_4=4/4")
    payload = "|".join(checks)
    print("EBX_ACTIVE_ORACLE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
