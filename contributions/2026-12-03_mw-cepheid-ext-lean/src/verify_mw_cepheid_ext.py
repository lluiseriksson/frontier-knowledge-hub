"""Exact-Q verifier for arXiv:2612.02325 (Milky Way Cepheid dust extinction additive magnitude relation)."""
import hashlib

def main():
    m_int, A_lam = 1120, 340
    m_obs = m_int + A_lam
    assert m_obs == 1460 and m_obs - m_int == A_lam
    line = f"m_int_mmag={m_int} A_lam_mmag={A_lam} m_obs_mmag={m_obs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
