"""Exact-Q verifier for arXiv:2612.02857 (SnapRecall cumulative memory routing fixed-budget slack)."""
import hashlib

def main():
    m_act, m_cum, B = 64, 160, 256
    slack = B - (m_act + m_cum)
    assert m_act + m_cum == 224 <= B and slack == 32
    line = f"active={m_act} cumulative={m_cum} budget={B} slack={slack}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
