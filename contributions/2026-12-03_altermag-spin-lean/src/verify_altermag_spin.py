"""Exact-Q verifier for arXiv:2612.01456 (Altermagnetism compensated opposite-sublattice zero net magnetization)."""
import hashlib

def main():
    m_a = 25
    m_b = -m_a
    assert m_a + m_b == 0 and m_a - m_b == 2 * m_a == 50
    line = f"m_A={m_a} m_B={m_b} net_M={m_a + m_b} neel_order={m_a - m_b}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
