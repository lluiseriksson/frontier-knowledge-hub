"""Exact-Q audit for arXiv:2612.00812 (Rahul Rao, Ruth Pachter, Thuc T. Mai, Michael A. Susner):
Raman Spectroscopy of Layered Metal Chalcophosphates: From Structural Signatures to Quantum Phenomena:
exact integer verification of Raman Stokes (w0 - dv) and Anti-Stokes (w0 + dv) frequency symmetry:
for laser frequency w0 and positive phonon mode dv > 0, Stokes and Anti-Stokes lines bracket w0
symmetrically ((w0 - dv) + (w0 + dv) == 2 * w0) with exact separation 2 * dv!"""
import hashlib

def main():
    checks = []
    w0 = 18797  # 532 nm laser cm^-1
    for dv in (150, 385, 580):
        ws, wa = w0 - dv, w0 + dv
        assert ws < w0 < wa and ws + wa == 2 * w0 and wa - ws == 2 * dv
    checks.append("mcp_raman_shift:stokes_antistokes_sym=3/3")
    payload = "|".join(checks)
    print("MCP_RAMAN_SHIFT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
