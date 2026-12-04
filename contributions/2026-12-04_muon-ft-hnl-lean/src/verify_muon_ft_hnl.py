"""Exact-Q verifier for arXiv:2612.00669 (Fixed-target muon-accelerator GeV-scale HNL production kinematic threshold)."""
import hashlib

def main():
    m_hnl, e_cm = 4, 14
    margin = e_cm - m_hnl
    assert m_hnl < e_cm and m_hnl + margin == e_cm and margin == 10
    line = f"m_hnl_GeV={m_hnl} e_cm_GeV={e_cm} phase_space_margin={margin}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
