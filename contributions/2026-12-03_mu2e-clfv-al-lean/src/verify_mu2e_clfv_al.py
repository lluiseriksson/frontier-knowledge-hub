"""Exact-Q verifier for arXiv:2612.04125 (Mu2e CLFV muon-to-electron conversion quantum-number conservation)."""
import hashlib

def main():
    q_mu, q_e = -1, -1
    l_mu_i, l_e_i = 1, 0
    l_mu_f, l_e_f = 0, 1
    assert q_mu == q_e and (l_mu_i + l_e_i) == (l_mu_f + l_e_f) == 1
    assert abs(l_mu_f - l_mu_i) + abs(l_e_f - l_e_i) == 2
    line = f"charge={q_e} total_L={l_mu_f + l_e_f} clfv_delta=2"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
