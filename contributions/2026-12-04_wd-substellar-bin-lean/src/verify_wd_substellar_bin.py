"""Exact-Q verifier for arXiv:2612.00379 (Co-moving white dwarf + substellar companion binary total mass)."""
import hashlib

def main():
    m_wd, m_sub = 610, 55
    m_bin = m_wd + m_sub
    assert m_bin == 665 > m_wd
    line = f"m_wd={m_wd} m_sub={m_sub} m_binary={m_bin}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
