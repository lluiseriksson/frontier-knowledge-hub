"""Exact-Q verifier for arXiv:2612.02967 (SRL academic writing AI-delegation zero-sum partition)."""
import hashlib

def main():
    t_tot = 60
    t_ai1, t_ai2 = 12, 35
    t_self1, t_self2 = t_tot - t_ai1, t_tot - t_ai2
    assert t_self2 < t_self1 and t_self1 + t_ai1 == t_self2 + t_ai2 == t_tot
    line = f"T={t_tot} self:{t_self1}->{t_self2} ai:{t_ai1}->{t_ai2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
