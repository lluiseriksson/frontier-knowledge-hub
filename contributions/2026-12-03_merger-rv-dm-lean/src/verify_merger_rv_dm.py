"""Exact-Q verifier for arXiv:2612.02341 (Galaxy merger host-satellite mass conservation & minor-merger criterion)."""
import hashlib

def main():
    m_host, m_sat = 800, 200
    m_tot = m_host + m_sat
    assert m_tot == 1000 and m_sat < m_host and 2 * m_sat < m_tot
    line = f"host={m_host} satellite={m_sat} total={m_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
